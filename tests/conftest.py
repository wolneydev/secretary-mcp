import os

import asyncpg
import pytest_asyncio

from secretary_mcp.db import ensure_schema

DEFAULT_URL = "postgresql://secretary:secretary@127.0.0.1:15432/secretary"


@pytest_asyncio.fixture
async def conn():
    url = os.environ.get("DATABASE_URL", DEFAULT_URL)
    connection = await asyncpg.connect(url)
    await ensure_schema(connection)
    transaction = connection.transaction()
    await transaction.start()
    await connection.execute(
        "TRUNCATE tarefa, item_agenda, tarefa_agenda, chave_acesso"
    )
    try:
        yield connection
    finally:
        await transaction.rollback()
        await connection.close()
