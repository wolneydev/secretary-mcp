from datetime import datetime, timedelta

import asyncpg

TITULO_MAX = 200
LISTA_MAX = 100
JANELA_MAX = timedelta(days=31)


class TituloInvalido(ValueError):
    """The title fails the length rule."""


class HorarioInvalido(ValueError):
    """The start or end datetime fails the schedule rule."""


class ItemAgendaNaoEncontrado(ValueError):
    """The agenda item id does not exist."""


def parse_horario(valor: str, nome: str) -> datetime:
    try:
        dt = datetime.fromisoformat(valor)
    except ValueError as exc:
        raise HorarioInvalido(f"A data {nome} não está em ISO-8601.") from exc
    if dt.tzinfo is None:
        raise HorarioInvalido(f"A data {nome} está sem fuso.")
    return dt


def _item_dict(row: asyncpg.Record) -> dict:
    return {
        "id": row["id"],
        "titulo": row["titulo"],
        "inicio": row["inicio"].isoformat(),
        "fim": row["fim"].isoformat(),
    }


async def criar_item_agenda(
    conn: asyncpg.Connection,
    titulo: str,
    inicio: str,
    fim: str,
) -> dict:
    if titulo == "":
        raise TituloInvalido("O título está vazio.")
    if len(titulo) > TITULO_MAX:
        raise TituloInvalido("O título tem mais de 200 caracteres.")
    inicio_dt = parse_horario(inicio, "início")
    fim_dt = parse_horario(fim, "fim")
    if fim_dt <= inicio_dt:
        raise HorarioInvalido("O fim não é posterior ao início.")
    row = await conn.fetchrow(
        """
        INSERT INTO item_agenda (titulo, inicio, fim)
        VALUES ($1, $2, $3)
        RETURNING id, titulo, inicio, fim
        """,
        titulo,
        inicio_dt,
        fim_dt,
    )
    return _item_dict(row)


async def listar_agenda(
    conn: asyncpg.Connection,
    inicio: str,
    fim: str,
) -> list[dict]:
    inicio_dt = parse_horario(inicio, "início")
    fim_dt = parse_horario(fim, "fim")
    if fim_dt - inicio_dt > JANELA_MAX:
        raise HorarioInvalido("A janela tem mais de 31 dias.")
    rows = await conn.fetch(
        """
        SELECT id, titulo, inicio, fim
        FROM item_agenda
        WHERE inicio < $2 AND fim > $1
        ORDER BY inicio ASC, id ASC
        LIMIT $3
        """,
        inicio_dt,
        fim_dt,
        LISTA_MAX,
    )
    return [_item_dict(row) for row in rows]


async def excluir_item_agenda(conn: asyncpg.Connection, item_id: int) -> dict:
    row = await conn.fetchrow(
        "DELETE FROM item_agenda WHERE id = $1 RETURNING id",
        item_id,
    )
    if row is None:
        raise ItemAgendaNaoEncontrado("O item da agenda não existe.")
    return {"id": row["id"]}
