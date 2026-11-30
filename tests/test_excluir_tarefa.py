import time

import pytest

from secretary_mcp.agenda import criar_item_agenda
from secretary_mcp.tarefas import TarefaNaoEncontrada, criar_tarefa, excluir_tarefa
from secretary_mcp.vinculo import ligar_tarefa_agenda

INICIO = "2026-11-30T10:00:00-03:00"
FIM = "2026-11-30T11:00:00-03:00"


async def test_exclui_tarefa(conn):
    tarefa = await criar_tarefa(conn, "Comprar pão")
    result = await excluir_tarefa(conn, tarefa["id"])
    row = await conn.fetchrow("SELECT id FROM tarefa WHERE id = $1", tarefa["id"])
    assert result["id"] == tarefa["id"]
    assert row is None


async def test_recusa_id_inexistente(conn):
    before = await conn.fetchval("SELECT COUNT(*) FROM tarefa")
    with pytest.raises(TarefaNaoEncontrada, match="não existe"):
        await excluir_tarefa(conn, 999999)
    after = await conn.fetchval("SELECT COUNT(*) FROM tarefa")
    assert after == before


async def test_apaga_vinculo(conn):
    tarefa = await criar_tarefa(conn, "Comprar pão")
    item = await criar_item_agenda(conn, "Mercado", INICIO, FIM)
    await ligar_tarefa_agenda(conn, tarefa["id"], item["id"])
    await excluir_tarefa(conn, tarefa["id"])
    vinculo = await conn.fetchrow(
        "SELECT tarefa_id FROM tarefa_agenda WHERE tarefa_id = $1",
        tarefa["id"],
    )
    item_row = await conn.fetchrow(
        "SELECT id FROM item_agenda WHERE id = $1",
        item["id"],
    )
    assert vinculo is None
    assert item_row is not None


async def test_chamada_termina_em_500_ms(conn):
    tarefa = await criar_tarefa(conn, "Comprar pão")
    await conn.fetchval("SELECT 1")
    start = time.perf_counter()
    await excluir_tarefa(conn, tarefa["id"])
    elapsed_ms = (time.perf_counter() - start) * 1000
    assert elapsed_ms < 500
