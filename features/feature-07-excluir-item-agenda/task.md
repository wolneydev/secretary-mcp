# Task: Excluir um item da agenda

## Summary
- Specification: A ferramenta excluir_item_agenda apaga um item no PostgreSQL.
- Implementation: O PostgreSQL apaga o item e o vínculo com ON DELETE CASCADE. A tarefa permanece.
- Validation: Os cinco testes pytest passaram.

## Tasks
| # | Task | Source file | Status |
|---|---|---|---|
| 1 | Garanta ON DELETE CASCADE de tarefa_agenda para item_agenda. | implementation.md | Done |
| 2 | Adicione a função de exclusão em secretary_mcp/agenda.py. | implementation.md | Done |
| 3 | Registre a ferramenta excluir_item_agenda no servidor MCP. | implementation.md | Done |
| 4 | Recuse um id inexistente. | implementation.md | Done |
| 5 | Apague a linha da tabela item_agenda. | implementation.md | Done |
| 6 | Devolva o id apagado. | implementation.md | Done |
| 7 | Escreva cinco testes com pytest-asyncio. | implementation.md | Done |

## Big picture
| Step | Source file | Status |
|---|---|---|
| What and why | specification.md | Done |
| How and tests | implementation.md | Done |
| Delivery check | validation.md | Done |

## Next action
A feature 7 está pronta. As sete funcionalidades do roadmap estão feitas.
