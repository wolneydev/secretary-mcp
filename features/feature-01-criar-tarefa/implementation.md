# Implementation: Criar uma tarefa

## Approach
O pacote secretary_mcp sobe o servidor MCP com o SDK oficial.
asyncpg insere a linha na tabela tarefa.
A ferramenta valida o título antes do insert.

## Steps
1. Crie o pacote secretary_mcp.
2. Exponha o servidor MCP na porta 18080.
3. Crie a tabela tarefa no PostgreSQL.
4. Abra o pool asyncpg com DATABASE_URL.
5. Registre a ferramenta criar_tarefa.
6. Recuse um título vazio.
7. Recuse um título com mais de 200 caracteres.
8. Grave o título e o valor feita igual a falso.
9. Devolva o id, o título e o campo feita.
10. Escreva cinco testes com pytest-asyncio.

## Files to change
- pyproject.toml
- secretary_mcp/__init__.py
- secretary_mcp/__main__.py
- secretary_mcp/db.py
- secretary_mcp/server.py
- secretary_mcp/tarefas.py
- tests/test_criar_tarefa.py
- Dockerfile
- docker-compose.yml

## Tests
| Test | Type | Expected result |
|---|---|---|
| test_cria_tarefa_com_titulo | integração | A resposta traz o id e o PostgreSQL tem uma linha. |
| test_recusa_titulo_vazio | integração | A chamada devolve erro e o PostgreSQL não ganha linha. |
| test_recusa_titulo_longo | integração | A chamada devolve erro e o PostgreSQL não ganha linha. |
| test_tarefa_nova_nao_esta_feita | integração | O campo feita é falso. |
| test_chamada_termina_em_500_ms | integração | A chamada termina em menos de 500 ms. |

## Risks
| Risk | Action |
|---|---|
| O PostgreSQL está parado. | A ferramenta devolve o erro de conexão. |
| A primeira conexão torna a chamada lenta. | O teste abre a conexão antes de medir os 500 ms. |
| Dois clientes gravam ao mesmo tempo. | O PostgreSQL gera um id diferente para cada linha. |
