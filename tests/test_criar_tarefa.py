import time

import pytest

from secretary_mcp.tarefas import criar_tarefa, TituloInvalido


async def test_cria_tarefa_com_titulo(conn):
    result = await criar_tarefa(conn, "Comprar pão")
    row = await conn.fetchrow(
        "SELECT id, titulo, feita FROM tarefa WHERE id = $1",
        result["id"],
    )
    assert result["id"] == row["id"]
    assert result["titulo"] == "Comprar pão"
    assert row["titulo"] == "Comprar pão"


async def test_recusa_titulo_vazio(conn):
    before = await conn.fetchval("SELECT COUNT(*) FROM tarefa")
    with pytest.raises(TituloInvalido, match="vazio"):
        await criar_tarefa(conn, "")
    after = await conn.fetchval("SELECT COUNT(*) FROM tarefa")
    assert after == before


async def test_recusa_titulo_longo(conn):
    before = await conn.fetchval("SELECT COUNT(*) FROM tarefa")
    with pytest.raises(TituloInvalido, match="200"):
        await criar_tarefa(conn, "a" * 201)
    after = await conn.fetchval("SELECT COUNT(*) FROM tarefa")
    assert after == before


async def test_tarefa_nova_nao_esta_feita(conn):
    result = await criar_tarefa(conn, "Ligar para o banco")
    assert result["feita"] is False
    feita = await conn.fetchval(
        "SELECT feita FROM tarefa WHERE id = $1",
        result["id"],
    )
    assert feita is False


async def test_chamada_termina_em_500_ms(conn):
    await conn.fetchval("SELECT 1")
    start = time.perf_counter()
    await criar_tarefa(conn, "Medir tempo")
    elapsed_ms = (time.perf_counter() - start) * 1000
    assert elapsed_ms < 500
