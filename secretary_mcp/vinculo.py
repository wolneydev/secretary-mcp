import asyncpg


class VinculoInvalido(ValueError):
    """The task id or agenda item id does not exist."""


async def ligar_tarefa_agenda(
    conn: asyncpg.Connection,
    tarefa_id: int,
    item_id: int,
) -> dict:
    tarefa = await conn.fetchval("SELECT id FROM tarefa WHERE id = $1", tarefa_id)
    if tarefa is None:
        raise VinculoInvalido("A tarefa não existe.")
    item = await conn.fetchval("SELECT id FROM item_agenda WHERE id = $1", item_id)
    if item is None:
        raise VinculoInvalido("O item da agenda não existe.")
    await conn.execute(
        """
        INSERT INTO tarefa_agenda (tarefa_id, item_id)
        VALUES ($1, $2)
        ON CONFLICT (tarefa_id)
        DO UPDATE SET item_id = EXCLUDED.item_id
        """,
        tarefa_id,
        item_id,
    )
    return {"tarefa_id": tarefa_id, "item_id": item_id}
