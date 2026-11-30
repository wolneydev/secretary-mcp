# Task: Excluir uma tarefa

## Summary
- Specification: A ferramenta excluir_tarefa apaga uma tarefa no PostgreSQL.
- Implementation: O PostgreSQL apaga a linha da tarefa e o vínculo com ON DELETE CASCADE.
- Validation: Os quatro testes pytest passaram.

## Tasks
| # | Task | Source file | Status |
|---|---|---|---|
| 1 | Garanta ON DELETE CASCADE de tarefa_agenda para tarefa. | implementation.md | Done |
| 2 | Adicione a função de exclusão em secretary_mcp/tarefas.py. | implementation.md | Done |
| 3 | Registre a ferramenta excluir_tarefa no servidor MCP. | implementation.md | Done |
| 4 | Recuse um id inexistente. | implementation.md | Done |
| 5 | Apague a linha da tabela tarefa. | implementation.md | Done |
| 6 | Devolva o id apagado. | implementation.md | Done |
| 7 | Escreva quatro testes com pytest-asyncio. | implementation.md | Done |

## Big picture
| Step | Source file | Status |
|---|---|---|
| What and why | specification.md | Done |
| How and tests | implementation.md | Done |
| Delivery check | validation.md | Done |

## Next action
A feature 6 está pronta. A próxima feature é Excluir um item da agenda.
