import asyncpg

TITULO_MAX = 200


class TituloInvalido(ValueError):
    """The title fails the length rule."""


class TarefaNaoEncontrada(ValueError):
    """The task id does not exist."""


async def criar_tarefa(conn: asyncpg.Connection, titulo: str) -> dict:
    if titulo == "":
        raise TituloInvalido("O título está vazio.")
    if len(titulo) > TITULO_MAX:
        raise TituloInvalido("O título tem mais de 200 caracteres.")
    row = await conn.fetchrow(
        """
        INSERT INTO tarefa (titulo, feita)
        VALUES ($1, FALSE)
        RETURNING id, titulo, feita
        """,
        titulo,
    )
    return {
        "id": row["id"],
        "titulo": row["titulo"],
        "feita": row["feita"],
    }


LISTA_MAX = 100


async def listar_tarefas(conn: asyncpg.Connection) -> list[dict]:
    rows = await conn.fetch(
        """
        SELECT id, titulo, feita
        FROM tarefa
        ORDER BY criada_em DESC, id DESC
        LIMIT $1
        """,
        LISTA_MAX,
    )
    return [
        {"id": row["id"], "titulo": row["titulo"], "feita": row["feita"]}
        for row in rows
    ]


async def excluir_tarefa(conn: asyncpg.Connection, tarefa_id: int) -> dict:
    row = await conn.fetchrow(
        "DELETE FROM tarefa WHERE id = $1 RETURNING id",
        tarefa_id,
    )
    if row is None:
        raise TarefaNaoEncontrada("A tarefa não existe.")
    return {"id": row["id"]}
