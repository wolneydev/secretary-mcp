import hashlib
import hmac
import os
from collections.abc import Mapping

import asyncpg


class ParentHashAusente(RuntimeError):
    """PARENT_HASH is missing."""


class AcessoNegado(ValueError):
    """The secret does not open a tool."""


def exigir_parent_hash() -> str:
    value = os.environ.get("PARENT_HASH")
    if value is None or value == "":
        raise ParentHashAusente("PARENT_HASH is missing.")
    return value


def authorization_de(headers: Mapping[str, str] | None) -> str | None:
    if not headers:
        return None
    return headers.get("authorization")


def _segredo_bearer(authorization: str | None) -> str | None:
    if authorization is None:
        return None
    prefixo = "Bearer "
    if not authorization.startswith(prefixo):
        return None
    token = authorization[len(prefixo) :]
    if token == "":
        return None
    return token


def sha256_hex(segredo: str) -> str:
    return hashlib.sha256(segredo.encode()).hexdigest()


async def autorizar(conn: asyncpg.Connection, authorization: str | None) -> None:
    segredo = _segredo_bearer(authorization)
    if segredo is None:
        raise AcessoNegado("O segredo está ausente.")
    if hmac.compare_digest(segredo, exigir_parent_hash()):
        return
    digest = sha256_hex(segredo)
    rows = await conn.fetch(
        "SELECT revogado FROM chave_acesso WHERE sha256 = $1",
        digest,
    )
    if not rows:
        raise AcessoNegado("O segredo está errado.")
    if any(not row["revogado"] for row in rows):
        return
    raise AcessoNegado("O hash está revogado.")


async def executar(conn: asyncpg.Connection, authorization: str | None, acao):
    await autorizar(conn, authorization)
    return await acao()
