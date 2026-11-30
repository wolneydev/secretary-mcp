import time
from datetime import datetime, timedelta, timezone

from secretary_mcp.auth import sha256_hex
from secretary_mcp.painel import atender_lista

PAI = "pai-secreto"
DIGESTO = "ab" * 32


async def _inserir(conn, nome: str, criada_em: datetime, revogado: bool = False) -> None:
    await conn.execute(
        """
        INSERT INTO chave_acesso (nome, sha256, revogado, criada_em)
        VALUES ($1, $2, $3, $4)
        """,
        nome,
        DIGESTO,
        revogado,
        criada_em,
    )


async def test_recusa_sem_hash_pai(conn, monkeypatch):
    monkeypatch.setenv("PARENT_HASH", PAI)
    await _inserir(conn, "claude", datetime(2026, 1, 2, tzinfo=timezone.utc))

    class SemLeitura:
        async def fetch(self, *_args, **_kwargs):
            raise AssertionError("leu a lista")

    status, html = await atender_lista(SemLeitura(), None)
    assert status == 400
    assert "ausente" in html
    assert "claude" not in html


async def test_item_traz_campos(conn, monkeypatch):
    monkeypatch.setenv("PARENT_HASH", PAI)
    quando = datetime(2026, 1, 2, 3, 4, 5, tzinfo=timezone.utc)
    await _inserir(conn, "claude", quando, revogado=True)
    status, html = await atender_lista(conn, f"Bearer {PAI}")
    assert status == 200
    assert "claude" in html
    assert quando.isoformat() in html
    assert "sim" in html


async def test_lista_nao_traz_segredo(conn, monkeypatch):
    monkeypatch.setenv("PARENT_HASH", PAI)
    segredo = "filho-secreto"
    await conn.execute(
        """
        INSERT INTO chave_acesso (nome, sha256, revogado)
        VALUES ($1, $2, FALSE)
        """,
        "claude",
        sha256_hex(segredo),
    )
    status, html = await atender_lista(conn, f"Bearer {PAI}")
    assert status == 200
    assert segredo not in html
    assert sha256_hex(segredo) not in html


async def test_primeira_linha_e_a_mais_nova(conn, monkeypatch):
    monkeypatch.setenv("PARENT_HASH", PAI)
    await _inserir(conn, "antiga", datetime(2026, 1, 1, tzinfo=timezone.utc))
    await _inserir(conn, "nova", datetime(2026, 1, 3, tzinfo=timezone.utc))
    status, html = await atender_lista(conn, f"Bearer {PAI}")
    assert status == 200
    assert html.index("nova") < html.index("antiga")


async def test_lista_vazia(conn, monkeypatch):
    monkeypatch.setenv("PARENT_HASH", PAI)
    status, html = await atender_lista(conn, f"Bearer {PAI}")
    assert status == 200
    assert "<td>" not in html


async def test_limita_a_100_hashes(conn, monkeypatch):
    monkeypatch.setenv("PARENT_HASH", PAI)
    base = datetime(2026, 1, 1, tzinfo=timezone.utc)
    for indice in range(101):
        await _inserir(conn, f"n{indice:03d}", base + timedelta(seconds=indice))
    status, html = await atender_lista(conn, f"Bearer {PAI}")
    assert status == 200
    assert html.count("<td>") == 300
    assert "n000" not in html
    assert "n100" in html


async def test_chamada_termina_em_500_ms(conn, monkeypatch):
    monkeypatch.setenv("PARENT_HASH", PAI)
    await conn.fetchval("SELECT 1")
    start = time.perf_counter()
    status, _html = await atender_lista(conn, f"Bearer {PAI}")
    elapsed_ms = (time.perf_counter() - start) * 1000
    assert status == 200
    assert elapsed_ms < 500
