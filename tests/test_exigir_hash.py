import time

import pytest

from secretary_mcp.auth import AcessoNegado, executar, sha256_hex
from secretary_mcp.server import run
from secretary_mcp.tarefas import criar_tarefa

PAI = "pai-secreto"


async def test_recusa_subida_sem_parent_hash(monkeypatch):
    monkeypatch.delenv("PARENT_HASH", raising=False)
    with pytest.raises(RuntimeError, match="PARENT_HASH"):
        run()


async def test_hash_pai_abre_ferramenta(conn, monkeypatch):
    monkeypatch.setenv("PARENT_HASH", PAI)
    result = await executar(
        conn,
        f"Bearer {PAI}",
        lambda: criar_tarefa(conn, "Comprar pão"),
    )
    row = await conn.fetchrow(
        "SELECT titulo FROM tarefa WHERE id = $1",
        result["id"],
    )
    assert result["titulo"] == "Comprar pão"
    assert row["titulo"] == "Comprar pão"


async def test_hash_filho_ativo_abre_ferramenta(conn, monkeypatch):
    monkeypatch.setenv("PARENT_HASH", PAI)
    segredo = "filho-ativo"
    await conn.execute(
        """
        INSERT INTO chave_acesso (nome, sha256, revogado)
        VALUES ($1, $2, FALSE)
        """,
        "claude",
        sha256_hex(segredo),
    )
    result = await executar(
        conn,
        f"Bearer {segredo}",
        lambda: criar_tarefa(conn, "Tarefa do filho"),
    )
    assert result["titulo"] == "Tarefa do filho"


async def test_recusa_segredo_ausente(conn, monkeypatch):
    monkeypatch.setenv("PARENT_HASH", PAI)
    before = await conn.fetchval("SELECT COUNT(*) FROM tarefa")
    with pytest.raises(AcessoNegado, match="ausente"):
        await executar(conn, None, lambda: criar_tarefa(conn, "Nao grava"))
    after = await conn.fetchval("SELECT COUNT(*) FROM tarefa")
    assert after == before


async def test_recusa_segredo_errado(conn, monkeypatch):
    monkeypatch.setenv("PARENT_HASH", PAI)
    before = await conn.fetchval("SELECT COUNT(*) FROM tarefa")
    with pytest.raises(AcessoNegado, match="errado"):
        await executar(
            conn,
            "Bearer segredo-errado",
            lambda: criar_tarefa(conn, "Nao grava"),
        )
    after = await conn.fetchval("SELECT COUNT(*) FROM tarefa")
    assert after == before


async def test_recusa_hash_revogado(conn, monkeypatch):
    monkeypatch.setenv("PARENT_HASH", PAI)
    segredo = "filho-revogado"
    await conn.execute(
        """
        INSERT INTO chave_acesso (nome, sha256, revogado)
        VALUES ($1, $2, TRUE)
        """,
        "codex",
        sha256_hex(segredo),
    )
    before = await conn.fetchval("SELECT COUNT(*) FROM tarefa")
    with pytest.raises(AcessoNegado, match="revogado"):
        await executar(
            conn,
            f"Bearer {segredo}",
            lambda: criar_tarefa(conn, "Nao grava"),
        )
    after = await conn.fetchval("SELECT COUNT(*) FROM tarefa")
    assert after == before


async def test_chamada_termina_em_500_ms(conn, monkeypatch):
    monkeypatch.setenv("PARENT_HASH", PAI)
    await conn.fetchval("SELECT 1")
    start = time.perf_counter()
    await executar(
        conn,
        f"Bearer {PAI}",
        lambda: criar_tarefa(conn, "Medir tempo"),
    )
    elapsed_ms = (time.perf_counter() - start) * 1000
    assert elapsed_ms < 500
