import time

import pytest

from secretary_mcp.agenda import HorarioInvalido, TituloInvalido, criar_item_agenda

INICIO = "2026-11-30T10:00:00-03:00"
FIM = "2026-11-30T11:00:00-03:00"


async def test_cria_item_valido(conn):
    result = await criar_item_agenda(conn, "Reunião", INICIO, FIM)
    row = await conn.fetchrow(
        "SELECT id, titulo, inicio, fim FROM item_agenda WHERE id = $1",
        result["id"],
    )
    assert result["id"] == row["id"]
    assert result["titulo"] == "Reunião"
    assert row["titulo"] == "Reunião"
    assert result["inicio"] == row["inicio"].isoformat()
    assert result["fim"] == row["fim"].isoformat()


async def test_recusa_fim_anterior(conn):
    before = await conn.fetchval("SELECT COUNT(*) FROM item_agenda")
    with pytest.raises(HorarioInvalido, match="posterior"):
        await criar_item_agenda(conn, "Reunião", FIM, INICIO)
    after = await conn.fetchval("SELECT COUNT(*) FROM item_agenda")
    assert after == before


async def test_recusa_titulo_vazio(conn):
    before = await conn.fetchval("SELECT COUNT(*) FROM item_agenda")
    with pytest.raises(TituloInvalido, match="vazio"):
        await criar_item_agenda(conn, "", INICIO, FIM)
    after = await conn.fetchval("SELECT COUNT(*) FROM item_agenda")
    assert after == before


async def test_recusa_titulo_longo(conn):
    before = await conn.fetchval("SELECT COUNT(*) FROM item_agenda")
    with pytest.raises(TituloInvalido, match="200"):
        await criar_item_agenda(conn, "a" * 201, INICIO, FIM)
    after = await conn.fetchval("SELECT COUNT(*) FROM item_agenda")
    assert after == before


async def test_recusa_data_sem_fuso(conn):
    before = await conn.fetchval("SELECT COUNT(*) FROM item_agenda")
    with pytest.raises(HorarioInvalido, match="fuso"):
        await criar_item_agenda(
            conn,
            "Reunião",
            "2026-11-30T10:00:00",
            FIM,
        )
    after = await conn.fetchval("SELECT COUNT(*) FROM item_agenda")
    assert after == before


async def test_chamada_termina_em_500_ms(conn):
    await conn.fetchval("SELECT 1")
    start = time.perf_counter()
    await criar_item_agenda(conn, "Reunião", INICIO, FIM)
    elapsed_ms = (time.perf_counter() - start) * 1000
    assert elapsed_ms < 500
