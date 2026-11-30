# Task: Criar um item da agenda

## Summary
- Specification: A ferramenta criar_item_agenda grava um item no PostgreSQL.
- Implementation: O servidor MCP valida o horário e insere a linha com asyncpg.
- Validation: Os seis testes pytest passaram.

## Tasks
| # | Task | Source file | Status |
|---|---|---|---|
| 1 | Crie o pacote secretary_mcp se ele não existe. | implementation.md | Done |
| 2 | Exponha o servidor MCP na porta 18080 se ele não escuta. | implementation.md | Done |
| 3 | Crie o Dockerfile e o docker-compose.yml se eles não existem. | implementation.md | Done |
| 4 | Crie a tabela item_agenda no PostgreSQL. | implementation.md | Done |
| 5 | Registre a ferramenta criar_item_agenda. | implementation.md | Done |
| 6 | Recuse um título vazio. | implementation.md | Done |
| 7 | Recuse um título com mais de 200 caracteres. | implementation.md | Done |
| 8 | Recuse um fim anterior ao início. | implementation.md | Done |
| 9 | Recuse uma data sem fuso. | implementation.md | Done |
| 10 | Grave o título, o início e o fim. | implementation.md | Done |
| 11 | Devolva o id, o título, o início e o fim. | implementation.md | Done |
| 12 | Escreva seis testes com pytest-asyncio. | implementation.md | Done |

## Big picture
| Step | Source file | Status |
|---|---|---|
| What and why | specification.md | Done |
| How and tests | implementation.md | Done |
| Delivery check | validation.md | Done |

## Next action
A feature 3 está pronta. A próxima feature é Listar a agenda.
