# Implementation: Criar um item da agenda

## Approach
O pacote secretary_mcp sobe o servidor MCP com o SDK oficial.
asyncpg insere a linha na tabela item_agenda.
A ferramenta valida o título, o início e o fim antes do insert.

## Steps
1. Crie o pacote secretary_mcp se ele não existe.
2. Exponha o servidor MCP na porta 18080 se ele não escuta.
3. Crie o Dockerfile e o docker-compose.yml se eles não existem.
4. Crie a tabela item_agenda no PostgreSQL.
5. Registre a ferramenta criar_item_agenda.
6. Recuse um título vazio.
7. Recuse um título com mais de 200 caracteres.
8. Recuse um fim anterior ao início.
9. Recuse uma data sem fuso.
10. Grave o título, o início e o fim.
11. Devolva o id, o título, o início e o fim.
12. Escreva seis testes com pytest-asyncio.

## Files to change
- pyproject.toml
- secretary_mcp/__init__.py
- secretary_mcp/__main__.py
- secretary_mcp/db.py
- secretary_mcp/server.py
- secretary_mcp/agenda.py
- tests/test_criar_item_agenda.py
- Dockerfile
- docker-compose.yml

## Tests
| Test | Type | Expected result |
|---|---|---|
| test_cria_item_valido | integração | A resposta traz o id e o PostgreSQL tem uma linha. |
| test_recusa_fim_anterior | integração | A chamada devolve erro e o PostgreSQL não ganha linha. |
| test_recusa_titulo_vazio | integração | A chamada devolve erro e o PostgreSQL não ganha linha. |
| test_recusa_titulo_longo | integração | A chamada devolve erro e o PostgreSQL não ganha linha. |
| test_recusa_data_sem_fuso | integração | A chamada devolve erro e o PostgreSQL não ganha linha. |
| test_chamada_termina_em_500_ms | integração | A chamada termina em menos de 500 ms. |

## Risks
| Risk | Action |
|---|---|
| O PostgreSQL está parado. | A ferramenta devolve o erro de conexão. |
| O início chega sem fuso. | A ferramenta devolve erro e não insere a linha. |
| A primeira conexão torna a chamada lenta. | O teste abre a conexão antes de medir os 500 ms. |
