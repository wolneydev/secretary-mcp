# Task: Ligar uma tarefa a um horário da agenda

## Summary
- Specification: A ferramenta ligar_tarefa_agenda grava o vínculo no PostgreSQL.
- Implementation: A tabela tarefa_agenda guarda um item para cada tarefa.
- Validation: Os quatro testes pytest passaram.

## Tasks
| # | Task | Source file | Status |
|---|---|---|---|
| 1 | Crie a tabela tarefa_agenda no PostgreSQL. | implementation.md | Done |
| 2 | Registre a ferramenta ligar_tarefa_agenda no servidor MCP. | implementation.md | Done |
| 3 | Recuse a chamada quando a tarefa não existe. | implementation.md | Done |
| 4 | Recuse a chamada quando o item não existe. | implementation.md | Done |
| 5 | Grave o par tarefa_id e item_id. | implementation.md | Done |
| 6 | Substitua o item quando a tarefa já tem vínculo. | implementation.md | Done |
| 7 | Devolva o id da tarefa e o id do item. | implementation.md | Done |
| 8 | Escreva quatro testes com pytest-asyncio. | implementation.md | Done |

## Big picture
| Step | Source file | Status |
|---|---|---|
| What and why | specification.md | Done |
| How and tests | implementation.md | Done |
| Delivery check | validation.md | Done |

## Next action
A feature 5 está pronta. As cinco funcionalidades do roadmap estão feitas.
