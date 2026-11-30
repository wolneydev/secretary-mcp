import time
from datetime import datetime, timedelta, timezone

from secretary_mcp.tarefas import criar_tarefa, listar_tarefas


async def test_devolve_ate_100_tarefas(conn):
    created = []
    for i in range(3):
        created.append(await criar_tarefa(conn, f"Tarefa {i}"))
    result = await listar_tarefas(conn)
    ids = {item["id"] for item in result}
    assert len(result) == 3
    for item in created:
        assert item["id"] in ids


async def test_limita_a_100_tarefas(conn):
    await conn.executemany(
        "INSERT INTO tarefa (titulo, feita) VALUES ($1, FALSE)",
        [(f"Tarefa {i}",) for i in range(101)],
    )
    result = await listar_tarefas(conn)
    assert len(result) == 100


async def test_primeira_tarefa_e_a_mais_nova(conn):
    agora = datetime.now(timezone.utc)
    await conn.execute(
        """
        INSERT INTO tarefa (titulo, feita, criada_em)
        VALUES ($1, FALSE, $2)
        """,
        "Antiga",
        agora - timedelta(seconds=10),
    )
    nova = await conn.fetchrow(
        """
        INSERT INTO tarefa (titulo, feita, criada_em)
        VALUES ($1, FALSE, $2)
        RETURNING id, criada_em
        """,
        "Nova",
        agora,
    )
    result = await listar_tarefas(conn)
    assert result[0]["id"] == nova["id"]
    assert result[0]["titulo"] == "Nova"


async def test_lista_vazia(conn):
    result = await listar_tarefas(conn)
    assert result == []


async def test_item_traz_campos(conn):
    created = await criar_tarefa(conn, "Campos")
    result = await listar_tarefas(conn)
    assert len(result) == 1
    item = result[0]
    assert set(item.keys()) == {"id", "titulo", "feita"}
    assert item["id"] == created["id"]
    assert item["titulo"] == "Campos"
    assert item["feita"] is False


async def test_chamada_termina_em_500_ms(conn):
    await conn.fetchval("SELECT 1")
    await conn.executemany(
        "INSERT INTO tarefa (titulo, feita) VALUES ($1, FALSE)",
        [(f"Tarefa {i}",) for i in range(101)],
    )
    start = time.perf_counter()
    await listar_tarefas(conn)
    elapsed_ms = (time.perf_counter() - start) * 1000
    assert elapsed_ms < 500
