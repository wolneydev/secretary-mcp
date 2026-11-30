import time

import pytest

from secretary_mcp.auth import AcessoNegado, executar, sha256_hex
from secretary_mcp.painel import atender_revogar
from secretary_mcp.tarefas import criar_tarefa

PAI = "pai-secreto"
SEGREDO = "filho-secreto"


async def _inserir(conn, nome: str, segredo: str = SEGREDO, revogado: bool = False) -> None:
    await conn.execute(
        """
        INSERT INTO chave_acesso (nome, sha256, revogado)
        VALUES ($1, $2, $3)
        """,
        nome,
        sha256_hex(segredo),
        revogado,
    )


async def test_recusa_sem_hash_pai(conn, monkeypatch):
    monkeypatch.setenv("PARENT_HASH", PAI)
    await _inserir(conn, "claude")
    antes = await conn.fetchrow(
        "SELECT nome, sha256, revogado FROM chave_acesso WHERE nome = $1",
        "claude",
    )
    status, html = await atender_revogar(conn, None, "claude")
    depois = await conn.fetchrow(
        "SELECT nome, sha256, revogado FROM chave_acesso WHERE nome = $1",
        "claude",
    )
    assert status == 400
    assert "ausente" in html
    assert depois == antes


async def test_revoga_pelo_nome(conn, monkeypatch):
    monkeypatch.setenv("PARENT_HASH", PAI)
    await _inserir(conn, "claude")
    status, html = await atender_revogar(conn, f"Bearer {PAI}", "claude")
    row = await conn.fetchrow(
        "SELECT nome, sha256, revogado FROM chave_acesso WHERE nome = $1",
        "claude",
    )
    assert status == 200
    assert "revogado" in html
    assert row["nome"] == "claude"
    assert row["sha256"] == sha256_hex(SEGREDO)
    assert row["revogado"] is True


async def test_hash_revogado_nao_abre_mcp(conn, monkeypatch):
    monkeypatch.setenv("PARENT_HASH", PAI)
    await _inserir(conn, "claude")
    status, _html = await atender_revogar(conn, f"Bearer {PAI}", "claude")
    assert status == 200
    before = await conn.fetchval("SELECT COUNT(*) FROM tarefa")
    with pytest.raises(AcessoNegado, match="revogado"):
        await executar(
            conn,
            f"Bearer {SEGREDO}",
            lambda: criar_tarefa(conn, "Nao grava"),
        )
    after = await conn.fetchval("SELECT COUNT(*) FROM tarefa")
    assert after == before


async def test_recusa_nome_inexistente(conn, monkeypatch):
    monkeypatch.setenv("PARENT_HASH", PAI)
    before = await conn.fetchval("SELECT COUNT(*) FROM chave_acesso")
    status, html = await atender_revogar(conn, f"Bearer {PAI}", "ninguem")
    after = await conn.fetchval("SELECT COUNT(*) FROM chave_acesso")
    assert status == 400
    assert "não existe" in html
    assert after == before


async def test_recusa_segunda_revogacao(conn, monkeypatch):
    monkeypatch.setenv("PARENT_HASH", PAI)
    await _inserir(conn, "claude")
    status, _html = await atender_revogar(conn, f"Bearer {PAI}", "claude")
    assert status == 200
    antes = await conn.fetchrow(
        "SELECT nome, sha256, revogado, criada_em FROM chave_acesso WHERE nome = $1",
        "claude",
    )
    status, html = await atender_revogar(conn, f"Bearer {PAI}", "claude")
    depois = await conn.fetchrow(
        "SELECT nome, sha256, revogado, criada_em FROM chave_acesso WHERE nome = $1",
        "claude",
    )
    assert status == 400
    assert "revogado" in html
    assert depois == antes


async def test_nao_revoga_hash_pai(conn, monkeypatch):
    monkeypatch.setenv("PARENT_HASH", PAI)
    before = await conn.fetchval("SELECT COUNT(*) FROM chave_acesso")
    status, html = await atender_revogar(conn, f"Bearer {PAI}", PAI)
    after = await conn.fetchval("SELECT COUNT(*) FROM chave_acesso")
    assert status == 400
    assert "não existe" in html
    assert after == before
    result = await executar(
        conn,
        f"Bearer {PAI}",
        lambda: criar_tarefa(conn, "Pai segue"),
    )
    assert result["titulo"] == "Pai segue"


async def test_chamada_termina_em_500_ms(conn, monkeypatch):
    monkeypatch.setenv("PARENT_HASH", PAI)
    await _inserir(conn, "medir")
    await conn.fetchval("SELECT 1")
    start = time.perf_counter()
    status, _html = await atender_revogar(conn, f"Bearer {PAI}", "medir")
    elapsed_ms = (time.perf_counter() - start) * 1000
    assert status == 200
    assert elapsed_ms < 500
