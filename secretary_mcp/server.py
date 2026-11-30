import asyncio

import uvicorn
from mcp.server.mcpserver import MCPServer
from mcp.server.mcpserver.context import Context

from secretary_mcp.auth import authorization_de, executar, exigir_parent_hash
from secretary_mcp.db import close_pool, open_pool
from secretary_mcp.painel import PORTA, app as painel_app
from secretary_mcp.agenda import criar_item_agenda as gravar_item_agenda
from secretary_mcp.agenda import excluir_item_agenda as apagar_item_agenda
from secretary_mcp.agenda import listar_agenda as ler_agenda
from secretary_mcp.tarefas import criar_tarefa as gravar_tarefa
from secretary_mcp.tarefas import excluir_tarefa as apagar_tarefa
from secretary_mcp.tarefas import listar_tarefas as ler_tarefas
from secretary_mcp.vinculo import ligar_tarefa_agenda as gravar_vinculo

mcp = MCPServer("secretary")


async def com_acesso(ctx: Context, acao):
    pool = await open_pool()
    async with pool.acquire() as conn:
        return await executar(conn, authorization_de(ctx.headers), lambda: acao(conn))


@mcp.tool(name="criar_tarefa")
async def criar_tarefa(titulo: str, ctx: Context) -> dict:
    """Cria uma tarefa no PostgreSQL e devolve id, título e feita."""
    return await com_acesso(ctx, lambda conn: gravar_tarefa(conn, titulo))


@mcp.tool(name="listar_tarefas")
async def listar_tarefas(ctx: Context) -> list[dict]:
    """Devolve até 100 tarefas, da mais nova para a mais antiga."""
    return await com_acesso(ctx, lambda conn: ler_tarefas(conn))


@mcp.tool(name="criar_item_agenda")
async def criar_item_agenda(titulo: str, inicio: str, fim: str, ctx: Context) -> dict:
    """Cria um item da agenda e devolve id, título, início e fim."""
    return await com_acesso(ctx, lambda conn: gravar_item_agenda(conn, titulo, inicio, fim))


@mcp.tool(name="listar_agenda")
async def listar_agenda(inicio: str, fim: str, ctx: Context) -> list[dict]:
    """Devolve até 100 itens da agenda que cruzam a janela pedida."""
    return await com_acesso(ctx, lambda conn: ler_agenda(conn, inicio, fim))


@mcp.tool(name="ligar_tarefa_agenda")
async def ligar_tarefa_agenda(tarefa_id: int, item_id: int, ctx: Context) -> dict:
    """Liga uma tarefa a um item da agenda e devolve os dois ids."""
    return await com_acesso(ctx, lambda conn: gravar_vinculo(conn, tarefa_id, item_id))


@mcp.tool(name="excluir_tarefa")
async def excluir_tarefa(tarefa_id: int, ctx: Context) -> dict:
    """Apaga uma tarefa no PostgreSQL e devolve o id."""
    return await com_acesso(ctx, lambda conn: apagar_tarefa(conn, tarefa_id))


@mcp.tool(name="excluir_item_agenda")
async def excluir_item_agenda(item_id: int, ctx: Context) -> dict:
    """Apaga um item da agenda no PostgreSQL e devolve o id."""
    return await com_acesso(ctx, lambda conn: apagar_item_agenda(conn, item_id))


def run() -> None:
    exigir_parent_hash()
    asyncio.run(_servir())


async def _servir() -> None:
    await open_pool()
    mcp_server = uvicorn.Server(
        uvicorn.Config(
            mcp.streamable_http_app(host="0.0.0.0"),
            host="0.0.0.0",
            port=18080,
            log_level="info",
        )
    )
    painel_server = uvicorn.Server(
        uvicorn.Config(painel_app, host="0.0.0.0", port=PORTA, log_level="info")
    )
    await asyncio.gather(mcp_server.serve(), painel_server.serve())


async def shutdown() -> None:
    await close_pool()
