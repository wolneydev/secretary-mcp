import time

from secretary_mcp.auth import sha256_hex
from secretary_mcp.painel import atender

PAI = "pai-secreto"


async def test_recusa_sem_hash_pai(conn, monkeypatch):
    monkeypatch.setenv("PARENT_HASH", PAI)
    before = await conn.fetchval("SELECT COUNT(*) FROM chave_acesso")
    status, html = await atender(conn, None, "claude")
    after = await conn.fetchval("SELECT COUNT(*) FROM chave_acesso")
    assert status == 400
    assert "ausente" in html
    assert after == before


async def test_gera_hash_com_nome(conn, monkeypatch):
    monkeypatch.setenv("PARENT_HASH", PAI)
    status, html = await atender(conn, f"Bearer {PAI}", "claude")
    row = await conn.fetchrow(
        "SELECT nome, sha256 FROM chave_acesso WHERE nome = $1",
        "claude",
    )
    assert status == 200
    assert html.count(row["sha256"]) == 0
    segredo = html.split("<p>")[2].split("</p>")[0]
    assert html.count(segredo) == 1
    assert row["sha256"] == sha256_hex(segredo)
    assert row["sha256"] != segredo


async def test_recusa_nome_vazio(conn, monkeypatch):
    monkeypatch.setenv("PARENT_HASH", PAI)
    before = await conn.fetchval("SELECT COUNT(*) FROM chave_acesso")
    status, html = await atender(conn, f"Bearer {PAI}", "   ")
    after = await conn.fetchval("SELECT COUNT(*) FROM chave_acesso")
    assert status == 400
    assert "vazio" in html
    assert after == before


async def test_recusa_nome_longo(conn, monkeypatch):
    monkeypatch.setenv("PARENT_HASH", PAI)
    before = await conn.fetchval("SELECT COUNT(*) FROM chave_acesso")
    status, html = await atender(conn, f"Bearer {PAI}", "a" * 81)
    after = await conn.fetchval("SELECT COUNT(*) FROM chave_acesso")
    assert status == 400
    assert "80" in html
    assert after == before


async def test_recusa_nome_repetido(conn, monkeypatch):
    monkeypatch.setenv("PARENT_HASH", PAI)
    status, _html = await atender(conn, f"Bearer {PAI}", "claude")
    assert status == 200
    before = await conn.fetchval("SELECT COUNT(*) FROM chave_acesso")
    status, html = await atender(conn, f"Bearer {PAI}", "claude")
    after = await conn.fetchval("SELECT COUNT(*) FROM chave_acesso")
    assert status == 400
    assert "existe" in html
    assert after == before


async def test_chamada_termina_em_500_ms(conn, monkeypatch):
    monkeypatch.setenv("PARENT_HASH", PAI)
    await conn.fetchval("SELECT 1")
    start = time.perf_counter()
    status, _html = await atender(conn, f"Bearer {PAI}", "medir")
    elapsed_ms = (time.perf_counter() - start) * 1000
    assert status == 200
    assert elapsed_ms < 500
