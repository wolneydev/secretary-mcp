import time

from secretary_mcp.auth import sha256_hex
from secretary_mcp.painel import (
    COOKIE_ADMIN,
    abrir_admin,
    atender_gerar_admin,
    cookie_admin,
    entrar_admin,
    responder_raiz,
)

PAI = "pai-secreto"
SEGREDO = "filho-secreto"


def _valor_cookie(cabecalho: str) -> str:
    return cabecalho.split(";", 1)[0].split("=", 1)[1]


async def _inserir(conn, nome: str = "claude") -> None:
    await conn.execute(
        """
        INSERT INTO chave_acesso (nome, sha256, revogado)
        VALUES ($1, $2, FALSE)
        """,
        nome,
        sha256_hex(SEGREDO),
    )


async def test_admin_sem_cookie_mostra_campo(conn, monkeypatch):
    monkeypatch.setenv("PARENT_HASH", PAI)
    await _inserir(conn)
    status, html = await abrir_admin(conn, None)
    assert status == 200
    assert 'name="hash"' in html
    assert 'type="password"' in html
    assert "claude" not in html
    assert "<table>" not in html


async def test_recusa_hash_vazio(conn, monkeypatch):
    monkeypatch.setenv("PARENT_HASH", PAI)
    await _inserir(conn)
    status, html, cabecalho = entrar_admin("   ")
    assert status == 400
    assert cabecalho is None
    assert "ausente" in html
    assert "claude" not in html
    assert "<table>" not in html


async def test_recusa_hash_errado(conn, monkeypatch):
    monkeypatch.setenv("PARENT_HASH", PAI)
    await _inserir(conn)
    status, html, cabecalho = entrar_admin("outro-hash")
    assert status == 400
    assert cabecalho is None
    assert "ausente" in html
    assert "claude" not in html
    assert "<table>" not in html


async def test_aceita_hash_pai(conn, monkeypatch):
    monkeypatch.setenv("PARENT_HASH", PAI)
    status, destino, cabecalho = entrar_admin(PAI)
    assert status == 303
    assert destino == "/admin"
    assert cabecalho is not None
    assert cabecalho.startswith(f"{COOKIE_ADMIN}=")
    assert "HttpOnly" in cabecalho
    assert "SameSite=Strict" in cabecalho
    assert "Path=/admin" in cabecalho
    assert "Max-Age" not in cabecalho
    assert _valor_cookie(cabecalho) == cookie_admin()
    assert _valor_cookie(cabecalho) != PAI


async def test_lista_com_cookie_sem_segredo(conn, monkeypatch):
    monkeypatch.setenv("PARENT_HASH", PAI)
    await _inserir(conn)
    status, html = await abrir_admin(conn, cookie_admin())
    assert status == 200
    assert 'name="nome"' in html
    assert 'action="/admin/gerar"' in html
    assert "claude" in html
    assert SEGREDO not in html
    assert sha256_hex(SEGREDO) not in html


async def test_recusa_gerar_sem_cookie(conn, monkeypatch):
    monkeypatch.setenv("PARENT_HASH", PAI)
    before = await conn.fetchval("SELECT COUNT(*) FROM chave_acesso")
    status, html = await atender_gerar_admin(conn, None, "novo")
    after = await conn.fetchval("SELECT COUNT(*) FROM chave_acesso")
    assert status == 400
    assert "ausente" in html
    assert after == before


async def test_gera_com_cookie(conn, monkeypatch):
    monkeypatch.setenv("PARENT_HASH", PAI)
    status, html = await atender_gerar_admin(conn, cookie_admin(), "claude")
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


async def test_raiz_nao_abre_painel():
    status, html = responder_raiz()
    assert status == 404
    assert 'name="nome"' not in html
    assert 'name="hash"' not in html


async def test_chamada_termina_em_500_ms(conn, monkeypatch):
    monkeypatch.setenv("PARENT_HASH", PAI)
    await conn.fetchval("SELECT 1")
    start = time.perf_counter()
    status, _html = await abrir_admin(conn, cookie_admin())
    elapsed_ms = (time.perf_counter() - start) * 1000
    assert status == 200
    assert elapsed_ms < 500
