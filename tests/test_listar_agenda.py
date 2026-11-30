import time

import pytest

from secretary_mcp.agenda import HorarioInvalido, criar_item_agenda, listar_agenda

JANELA_INICIO = "2026-11-30T00:00:00-03:00"
JANELA_FIM = "2026-11-30T23:59:59-03:00"


async def test_devolve_itens_da_janela(conn):
    dentro = await criar_item_agenda(
        conn,
        "Dentro",
        "2026-11-30T10:00:00-03:00",
        "2026-11-30T11:00:00-03:00",
    )
    await criar_item_agenda(
        conn,
        "Fora",
        "2026-12-01T10:00:00-03:00",
        "2026-12-01T11:00:00-03:00",
    )
    result = await listar_agenda(conn, JANELA_INICIO, JANELA_FIM)
    ids = {item["id"] for item in result}
    assert len(result) == 1
    assert dentro["id"] in ids


async def test_lista_vazia(conn):
    await criar_item_agenda(
        conn,
        "Fora",
        "2026-12-01T10:00:00-03:00",
        "2026-12-01T11:00:00-03:00",
    )
    result = await listar_agenda(conn, JANELA_INICIO, JANELA_FIM)
    assert result == []


async def test_item_traz_campos(conn):
    created = await criar_item_agenda(
        conn,
        "Campos",
        "2026-11-30T10:00:00-03:00",
        "2026-11-30T11:00:00-03:00",
    )
    result = await listar_agenda(conn, JANELA_INICIO, JANELA_FIM)
    assert len(result) == 1
    item = result[0]
    assert set(item.keys()) == {"id", "titulo", "inicio", "fim"}
    assert item["id"] == created["id"]
    assert item["titulo"] == "Campos"


async def test_recusa_janela_longa(conn):
    with pytest.raises(HorarioInvalido, match="31"):
        await listar_agenda(
            conn,
            "2026-11-01T00:00:00-03:00",
            "2026-12-03T00:00:00-03:00",
        )


async def test_recusa_data_sem_fuso(conn):
    with pytest.raises(HorarioInvalido, match="fuso"):
        await listar_agenda(conn, "2026-11-30T00:00:00", JANELA_FIM)


async def test_primeira_linha_e_a_mais_cedo(conn):
    tarde = await criar_item_agenda(
        conn,
        "Tarde",
        "2026-11-30T15:00:00-03:00",
        "2026-11-30T16:00:00-03:00",
    )
    cedo = await criar_item_agenda(
        conn,
        "Cedo",
        "2026-11-30T09:00:00-03:00",
        "2026-11-30T10:00:00-03:00",
    )
    result = await listar_agenda(conn, JANELA_INICIO, JANELA_FIM)
    assert result[0]["id"] == cedo["id"]
    assert result[1]["id"] == tarde["id"]


async def test_chamada_termina_em_500_ms(conn):
    await conn.fetchval("SELECT 1")
    await criar_item_agenda(
        conn,
        "Reunião",
        "2026-11-30T10:00:00-03:00",
        "2026-11-30T11:00:00-03:00",
    )
    start = time.perf_counter()
    await listar_agenda(conn, JANELA_INICIO, JANELA_FIM)
    elapsed_ms = (time.perf_counter() - start) * 1000
    assert elapsed_ms < 500
