# Task: Listar tarefas

## Summary
- Specification: A ferramenta listar_tarefas devolve as tarefas do PostgreSQL.
- Implementation: A consulta ordena por criada_em e limita o resultado a 100 linhas.
- Validation: Os seis testes pytest passaram.

## Tasks
| # | Task | Source file | Status |
|---|---|---|---|
| 1 | Adicione a função de lista em secretary_mcp/tarefas.py. | implementation.md | Done |
| 2 | Registre a ferramenta listar_tarefas no servidor MCP. | implementation.md | Done |
| 3 | Leia no máximo 100 linhas da tabela tarefa. | implementation.md | Done |
| 4 | Ordene as linhas da mais nova para a mais antiga. | implementation.md | Done |
| 5 | Devolva o id, o título e o campo feita de cada linha. | implementation.md | Done |
| 6 | Devolva uma lista vazia quando a tabela não tem linha. | implementation.md | Done |
| 7 | Escreva seis testes com pytest-asyncio. | implementation.md | Done |

## Big picture
| Step | Source file | Status |
|---|---|---|
| What and why | specification.md | Done |
| How and tests | implementation.md | Done |
| Delivery check | validation.md | Done |

## Next action
A feature 2 está pronta. A próxima feature é Criar um item da agenda.
