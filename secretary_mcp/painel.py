import hashlib
import hmac
from html import escape
from secrets import token_urlsafe
from urllib.parse import parse_qs

import asyncpg
from asyncpg.exceptions import UniqueViolationError
from starlette.applications import Starlette
from starlette.requests import Request
from starlette.responses import HTMLResponse, RedirectResponse
from starlette.routing import Route

from secretary_mcp.auth import exigir_parent_hash, sha256_hex
from secretary_mcp.db import open_pool

PORTA = 18081
NOME_MAX = 80
LISTA_MAX = 100
COOKIE_ADMIN = "painel_admin"
COOKIE_PATH = "/admin"


class PainelNegado(ValueError):
    """The caller did not send PARENT_HASH."""


class NomeInvalido(ValueError):
    """The name fails the length rule."""


class NomeRepetido(ValueError):
    """The name already exists in chave_acesso."""


class NomeInexistente(ValueError):
    """The name is not in chave_acesso."""


class JaRevogado(ValueError):
    """The row is already revoked."""


def _bearer(authorization: str | None) -> str | None:
    if authorization is None:
        return None
    prefixo = "Bearer "
    if not authorization.startswith(prefixo):
        return None
    token = authorization[len(prefixo) :]
    if token == "":
        return None
    return token


def _confere_pai(valor: str) -> bool:
    pai = exigir_parent_hash()
    if len(valor) != len(pai):
        return False
    return hmac.compare_digest(valor, pai)


def _exigir_pai(authorization: str | None) -> None:
    token = _bearer(authorization)
    if token is None or not _confere_pai(token):
        raise PainelNegado("O hash pai está ausente.")


def cookie_admin() -> str:
    return hmac.new(
        exigir_parent_hash().encode(),
        b"painel",
        hashlib.sha256,
    ).hexdigest()


def cabecalho_cookie(valor: str) -> str:
    return f"{COOKIE_ADMIN}={valor}; HttpOnly; SameSite=Strict; Path={COOKIE_PATH}"


def cookie_valido(valor: str | None) -> bool:
    if valor is None or valor == "":
        return False
    esperado = cookie_admin()
    if len(valor) != len(esperado):
        return False
    return hmac.compare_digest(valor, esperado)


def pagina_login() -> str:
    return (
        "<!DOCTYPE html>"
        '<html lang="pt"><head><meta charset="utf-8"><title>Admin</title></head>'
        "<body><form method=\"post\" action=\"/admin\">"
        "<label>Hash <input name=\"hash\" type=\"password\"></label>"
        "<button type=\"submit\">Entrar</button>"
        "</form></body></html>"
    )


def pagina_gerado(segredo: str) -> str:
    return (
        "<!DOCTYPE html>"
        '<html lang="pt"><head><meta charset="utf-8"><title>Hash</title></head>'
        "<body><p>O segredo aparece uma vez.</p>"
        f"<p>{escape(segredo)}</p></body></html>"
    )


def pagina_erro(mensagem: str) -> str:
    return (
        "<!DOCTYPE html>"
        '<html lang="pt"><head><meta charset="utf-8"><title>Erro</title></head>'
        f"<body><p>{escape(mensagem)}</p></body></html>"
    )


async def _gravar_filho(conn: asyncpg.Connection, nome: str) -> str:
    nome = nome.strip()
    if nome == "":
        raise NomeInvalido("O nome está vazio.")
    if len(nome) > NOME_MAX:
        raise NomeInvalido("O nome tem mais de 80 caracteres.")
    segredo = token_urlsafe(32)
    try:
        async with conn.transaction():
            await conn.execute(
                """
                INSERT INTO chave_acesso (nome, sha256, revogado)
                VALUES ($1, $2, FALSE)
                """,
                nome,
                sha256_hex(segredo),
            )
    except UniqueViolationError:
        raise NomeRepetido("O nome já existe.") from None
    return segredo


async def gerar_hash(conn: asyncpg.Connection, authorization: str | None, nome: str) -> str:
    _exigir_pai(authorization)
    return await _gravar_filho(conn, nome)


def _tabela(itens: list[dict]) -> str:
    linhas = []
    for item in itens:
        revogado = "sim" if item["revogado"] else "não"
        quando = escape(item["criada_em"].isoformat())
        linhas.append(
            "<tr>"
            f"<td>{escape(item['nome'])}</td>"
            f"<td>{quando}</td>"
            f"<td>{revogado}</td>"
            "</tr>"
        )
    return (
        "<table>"
        "<tr><th>Nome</th><th>Criação</th><th>Revogado</th></tr>"
        f"{''.join(linhas)}</table>"
    )


def pagina_lista(itens: list[dict]) -> str:
    return (
        "<!DOCTYPE html>"
        '<html lang="pt"><head><meta charset="utf-8"><title>Hashes</title></head>'
        f"<body>{_tabela(itens)}</body></html>"
    )


def pagina_admin(itens: list[dict]) -> str:
    return (
        "<!DOCTYPE html>"
        '<html lang="pt"><head><meta charset="utf-8"><title>Admin</title></head>'
        "<body><form method=\"post\" action=\"/admin/gerar\">"
        "<label>Nome <input name=\"nome\" maxlength=\"80\"></label>"
        "<button type=\"submit\">Gerar</button>"
        "</form>"
        f"{_tabela(itens)}</body></html>"
    )


async def _ler_linhas(conn: asyncpg.Connection) -> list[dict]:
    rows = await conn.fetch(
        """
        SELECT nome, criada_em, revogado
        FROM chave_acesso
        ORDER BY criada_em DESC, nome ASC
        LIMIT $1
        """,
        LISTA_MAX,
    )
    return [
        {
            "nome": row["nome"],
            "criada_em": row["criada_em"],
            "revogado": row["revogado"],
        }
        for row in rows
    ]


async def ler_hashes(conn: asyncpg.Connection, authorization: str | None) -> list[dict]:
    _exigir_pai(authorization)
    return await _ler_linhas(conn)


async def atender_lista(
    conn: asyncpg.Connection, authorization: str | None
) -> tuple[int, str]:
    try:
        itens = await ler_hashes(conn, authorization)
    except PainelNegado as exc:
        return 400, pagina_erro(str(exc))
    return 200, pagina_lista(itens)


def pagina_revogado(nome: str) -> str:
    return (
        "<!DOCTYPE html>"
        '<html lang="pt"><head><meta charset="utf-8"><title>Revogado</title></head>'
        "<body><p>O hash foi revogado.</p>"
        f"<p>{escape(nome)}</p></body></html>"
    )


async def revogar_hash(conn: asyncpg.Connection, authorization: str | None, nome: str) -> str:
    _exigir_pai(authorization)
    nome = nome.strip()
    if nome == "":
        raise NomeInvalido("O nome está vazio.")
    row = await conn.fetchrow(
        "SELECT revogado FROM chave_acesso WHERE nome = $1",
        nome,
    )
    if row is None:
        raise NomeInexistente("O nome não existe.")
    if row["revogado"]:
        raise JaRevogado("O hash já está revogado.")
    await conn.execute(
        "UPDATE chave_acesso SET revogado = TRUE WHERE nome = $1",
        nome,
    )
    return nome


async def atender_revogar(
    conn: asyncpg.Connection, authorization: str | None, nome: str
) -> tuple[int, str]:
    try:
        nome_revogado = await revogar_hash(conn, authorization, nome)
    except (PainelNegado, NomeInvalido, NomeInexistente, JaRevogado) as exc:
        return 400, pagina_erro(str(exc))
    return 200, pagina_revogado(nome_revogado)


async def atender(
    conn: asyncpg.Connection, authorization: str | None, nome: str
) -> tuple[int, str]:
    try:
        segredo = await gerar_hash(conn, authorization, nome)
    except (PainelNegado, NomeInvalido, NomeRepetido) as exc:
        return 400, pagina_erro(str(exc))
    return 200, pagina_gerado(segredo)


async def get_hashes(request: Request) -> HTMLResponse:
    pool = await open_pool()
    async with pool.acquire() as conn:
        status, html = await atender_lista(conn, request.headers.get("authorization"))
    return HTMLResponse(html, status_code=status)


def entrar_admin(valor: str) -> tuple[int, str, str | None]:
    valor = valor.strip()
    if valor == "" or not _confere_pai(valor):
        return 400, pagina_erro("O hash pai está ausente."), None
    return 303, "/admin", cabecalho_cookie(cookie_admin())


async def abrir_admin(conn: asyncpg.Connection, cookie: str | None) -> tuple[int, str]:
    if not cookie_valido(cookie):
        return 200, pagina_login()
    return 200, pagina_admin(await _ler_linhas(conn))


async def atender_gerar_admin(
    conn: asyncpg.Connection, cookie: str | None, nome: str
) -> tuple[int, str]:
    try:
        if not cookie_valido(cookie):
            raise PainelNegado("O hash pai está ausente.")
        segredo = await _gravar_filho(conn, nome)
    except (PainelNegado, NomeInvalido, NomeRepetido) as exc:
        return 400, pagina_erro(str(exc))
    return 200, pagina_gerado(segredo)


def responder_raiz() -> tuple[int, str]:
    return 404, ""


def _aplicar_cookie(response: RedirectResponse, cabecalho: str) -> None:
    valor = cabecalho.split(";", 1)[0].split("=", 1)[1]
    response.set_cookie(
        key=COOKIE_ADMIN,
        value=valor,
        path=COOKIE_PATH,
        httponly=True,
        samesite="strict",
    )


async def get_raiz(_request: Request) -> HTMLResponse:
    status, html = responder_raiz()
    return HTMLResponse(html, status_code=status)


async def get_admin(request: Request) -> HTMLResponse:
    pool = await open_pool()
    async with pool.acquire() as conn:
        status, html = await abrir_admin(conn, request.cookies.get(COOKIE_ADMIN))
    return HTMLResponse(html, status_code=status)


async def post_admin(request: Request) -> HTMLResponse | RedirectResponse:
    body = (await request.body()).decode()
    valor = parse_qs(body).get("hash", [""])[0]
    status, destino, cabecalho = entrar_admin(valor)
    if cabecalho is None:
        return HTMLResponse(destino, status_code=status)
    response = RedirectResponse(url=destino, status_code=status)
    _aplicar_cookie(response, cabecalho)
    return response


async def post_gerar_admin(request: Request) -> HTMLResponse:
    body = (await request.body()).decode()
    nome = parse_qs(body).get("nome", [""])[0]
    pool = await open_pool()
    async with pool.acquire() as conn:
        status, html = await atender_gerar_admin(
            conn, request.cookies.get(COOKIE_ADMIN), nome
        )
    return HTMLResponse(html, status_code=status)


async def post_revogar(request: Request) -> HTMLResponse:
    body = (await request.body()).decode()
    nome = parse_qs(body).get("nome", [""])[0]
    pool = await open_pool()
    async with pool.acquire() as conn:
        status, html = await atender_revogar(
            conn, request.headers.get("authorization"), nome
        )
    return HTMLResponse(html, status_code=status)


async def post_gerar(request: Request) -> HTMLResponse:
    body = (await request.body()).decode()
    nome = parse_qs(body).get("nome", [""])[0]
    pool = await open_pool()
    async with pool.acquire() as conn:
        status, html = await atender(conn, request.headers.get("authorization"), nome)
    return HTMLResponse(html, status_code=status)


app = Starlette(
    routes=[
        Route("/", endpoint=get_raiz, methods=["GET"]),
        Route("/admin", endpoint=get_admin, methods=["GET"]),
        Route("/admin", endpoint=post_admin, methods=["POST"]),
        Route("/admin/gerar", endpoint=post_gerar_admin, methods=["POST"]),
        Route("/hashes", endpoint=get_hashes, methods=["GET"]),
        Route("/gerar", endpoint=post_gerar, methods=["POST"]),
        Route("/revogar", endpoint=post_revogar, methods=["POST"]),
    ]
)
