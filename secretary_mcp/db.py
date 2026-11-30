import os

import asyncpg

CREATE_TAREFA = """
CREATE TABLE IF NOT EXISTS tarefa (
    id SERIAL PRIMARY KEY,
    titulo VARCHAR(200) NOT NULL,
    feita BOOLEAN NOT NULL DEFAULT FALSE,
    criada_em TIMESTAMPTZ NOT NULL DEFAULT NOW()
)
"""

CREATE_ITEM_AGENDA = """
CREATE TABLE IF NOT EXISTS item_agenda (
    id SERIAL PRIMARY KEY,
    titulo VARCHAR(200) NOT NULL,
    inicio TIMESTAMPTZ NOT NULL,
    fim TIMESTAMPTZ NOT NULL
)
"""

CREATE_CHAVE_ACESSO = """
CREATE TABLE IF NOT EXISTS chave_acesso (
    nome VARCHAR(80) PRIMARY KEY,
    sha256 VARCHAR(64) NOT NULL,
    revogado BOOLEAN NOT NULL DEFAULT FALSE,
    criada_em TIMESTAMPTZ NOT NULL DEFAULT NOW()
)
"""

CREATE_TAREFA_AGENDA = """
CREATE TABLE IF NOT EXISTS tarefa_agenda (
    tarefa_id INTEGER PRIMARY KEY REFERENCES tarefa (id) ON DELETE CASCADE,
    item_id INTEGER NOT NULL REFERENCES item_agenda (id) ON DELETE CASCADE
)
"""

ENSURE_TAREFA_AGENDA_CASCADE = """
ALTER TABLE tarefa_agenda
    DROP CONSTRAINT IF EXISTS tarefa_agenda_tarefa_id_fkey,
    DROP CONSTRAINT IF EXISTS tarefa_agenda_item_id_fkey,
    ADD CONSTRAINT tarefa_agenda_tarefa_id_fkey
        FOREIGN KEY (tarefa_id) REFERENCES tarefa (id) ON DELETE CASCADE,
    ADD CONSTRAINT tarefa_agenda_item_id_fkey
        FOREIGN KEY (item_id) REFERENCES item_agenda (id) ON DELETE CASCADE
"""

_pool: asyncpg.Pool | None = None


def database_url() -> str:
    url = os.environ.get("DATABASE_URL")
    if not url:
        raise RuntimeError("DATABASE_URL is missing.")
    return url


async def open_pool() -> asyncpg.Pool:
    global _pool
    if _pool is None:
        _pool = await asyncpg.create_pool(database_url())
        async with _pool.acquire() as conn:
            await ensure_schema(conn)
    return _pool


async def close_pool() -> None:
    global _pool
    if _pool is not None:
        await _pool.close()
        _pool = None


async def ensure_schema(conn: asyncpg.Connection) -> None:
    await conn.execute(CREATE_TAREFA)
    await conn.execute(CREATE_ITEM_AGENDA)
    await conn.execute(CREATE_TAREFA_AGENDA)
    await conn.execute(CREATE_CHAVE_ACESSO)
    await conn.execute(ENSURE_TAREFA_AGENDA_CASCADE)
