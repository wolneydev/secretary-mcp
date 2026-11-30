import time

import pytest

from secretary_mcp.agenda import criar_item_agenda
from secretary_mcp.tarefas import criar_tarefa
from secretary_mcp.vinculo import VinculoInvalido, ligar_tarefa_agenda

INICIO = "2026-11-30T10:00:00-03:00"
FIM = "2026-11-30T11:00:00-03:00"


async def test_grava_vinculo(conn):
    tarefa = await criar_tarefa(conn, "Comprar pão")
    item = await criar_item_agenda(conn, "Mercado", INICIO, FIM)
    result = await ligar_tarefa_agenda(conn, tarefa["id"], item["id"])
    row = await conn.fetchrow(
        "SELECT tarefa_id, item_id FROM tarefa_agenda WHERE tarefa_id = $1",
        tarefa["id"],
    )
    assert result["tarefa_id"] == tarefa["id"]
    assert result["item_id"] == item["id"]
    assert row["tarefa_id"] == tarefa["id"]
    assert row["item_id"] == item["id"]


async def test_recusa_id_inexistente(conn):
    tarefa = await criar_tarefa(conn, "Comprar pão")
    item = await criar_item_agenda(conn, "Mercado", INICIO, FIM)
    before = await conn.fetchval("SELECT COUNT(*) FROM tarefa_agenda")
    with pytest.raises(VinculoInvalido, match="tarefa"):
        await ligar_tarefa_agenda(conn, tarefa["id"] + 999, item["id"])
    with pytest.raises(VinculoInvalido, match="item"):
        await ligar_tarefa_agenda(conn, tarefa["id"], item["id"] + 999)
    after = await conn.fetchval("SELECT COUNT(*) FROM tarefa_agenda")
    assert after == before


async def test_substitui_item_anterior(conn):
    tarefa = await criar_tarefa(conn, "Comprar pão")
    item_um = await criar_item_agenda(conn, "Manhã", INICIO, FIM)
    item_dois = await criar_item_agenda(
        conn,
        "Tarde",
        "2026-11-30T15:00:00-03:00",
        "2026-11-30T16:00:00-03:00",
    )
    await ligar_tarefa_agenda(conn, tarefa["id"], item_um["id"])
    result = await ligar_tarefa_agenda(conn, tarefa["id"], item_dois["id"])
    count = await conn.fetchval("SELECT COUNT(*) FROM tarefa_agenda")
    item_id = await conn.fetchval(
        "SELECT item_id FROM tarefa_agenda WHERE tarefa_id = $1",
        tarefa["id"],
    )
    assert count == 1
    assert result["item_id"] == item_dois["id"]
    assert item_id == item_dois["id"]


async def test_chamada_termina_em_500_ms(conn):
    tarefa = await criar_tarefa(conn, "Comprar pão")
    item = await criar_item_agenda(conn, "Mercado", INICIO, FIM)
    await conn.fetchval("SELECT 1")
    start = time.perf_counter()
    await ligar_tarefa_agenda(conn, tarefa["id"], item["id"])
    elapsed_ms = (time.perf_counter() - start) * 1000
    assert elapsed_ms < 500
