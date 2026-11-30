import time

import pytest

from secretary_mcp.agenda import (
    ItemAgendaNaoEncontrado,
    criar_item_agenda,
    excluir_item_agenda,
)
from secretary_mcp.tarefas import criar_tarefa
from secretary_mcp.vinculo import ligar_tarefa_agenda

INICIO = "2026-11-30T10:00:00-03:00"
FIM = "2026-11-30T11:00:00-03:00"


async def test_exclui_item(conn):
    item = await criar_item_agenda(conn, "Reunião", INICIO, FIM)
    result = await excluir_item_agenda(conn, item["id"])
    row = await conn.fetchrow("SELECT id FROM item_agenda WHERE id = $1", item["id"])
    assert result["id"] == item["id"]
    assert row is None


async def test_recusa_id_inexistente(conn):
    before = await conn.fetchval("SELECT COUNT(*) FROM item_agenda")
    with pytest.raises(ItemAgendaNaoEncontrado, match="não existe"):
        await excluir_item_agenda(conn, 999999)
    after = await conn.fetchval("SELECT COUNT(*) FROM item_agenda")
    assert after == before


async def test_apaga_vinculo(conn):
    tarefa = await criar_tarefa(conn, "Comprar pão")
    item = await criar_item_agenda(conn, "Mercado", INICIO, FIM)
    await ligar_tarefa_agenda(conn, tarefa["id"], item["id"])
    await excluir_item_agenda(conn, item["id"])
    vinculo = await conn.fetchrow(
        "SELECT item_id FROM tarefa_agenda WHERE item_id = $1",
        item["id"],
    )
    assert vinculo is None


async def test_mantem_tarefa(conn):
    tarefa = await criar_tarefa(conn, "Comprar pão")
    item = await criar_item_agenda(conn, "Mercado", INICIO, FIM)
    await ligar_tarefa_agenda(conn, tarefa["id"], item["id"])
    await excluir_item_agenda(conn, item["id"])
    tarefa_row = await conn.fetchrow(
        "SELECT id FROM tarefa WHERE id = $1",
        tarefa["id"],
    )
    assert tarefa_row is not None


async def test_chamada_termina_em_500_ms(conn):
    item = await criar_item_agenda(conn, "Reunião", INICIO, FIM)
    await conn.fetchval("SELECT 1")
    start = time.perf_counter()
    await excluir_item_agenda(conn, item["id"])
    elapsed_ms = (time.perf_counter() - start) * 1000
    assert elapsed_ms < 500
