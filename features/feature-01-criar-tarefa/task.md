# Task: Criar uma tarefa

## Summary
- Specification: A ferramenta criar_tarefa grava uma tarefa no PostgreSQL.
- Implementation: O servidor MCP insere a linha com asyncpg e devolve o id.
- Validation: Os cinco testes pytest passaram.

## Tasks
| # | Task | Source file | Status |
|---|---|---|---|
| 1 | Crie o pacote secretary_mcp. | implementation.md | Done |
| 2 | Exponha o servidor MCP na porta 18080. | implementation.md | Done |
| 3 | Crie a tabela tarefa no PostgreSQL. | implementation.md | Done |
| 4 | Abra o pool asyncpg com DATABASE_URL. | implementation.md | Done |
| 5 | Registre a ferramenta criar_tarefa. | implementation.md | Done |
| 6 | Recuse um título vazio. | implementation.md | Done |
| 7 | Recuse um título com mais de 200 caracteres. | implementation.md | Done |
| 8 | Grave o título e o valor feita igual a falso. | implementation.md | Done |
| 9 | Devolva o id, o título e o campo feita. | implementation.md | Done |
| 10 | Escreva cinco testes com pytest-asyncio. | implementation.md | Done |

## Big picture
| Step | Source file | Status |
|---|---|---|
| What and why | specification.md | Done |
| How and tests | implementation.md | Done |
| Delivery check | validation.md | Done |

## Next action
A feature 1 está pronta. A próxima feature é Listar tarefas.
