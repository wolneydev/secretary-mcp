# Task: Listar a agenda

## Summary
- Specification: A ferramenta listar_agenda devolve os itens que cruzam a janela.
- Implementation: A consulta limita a janela a 31 dias e devolve no máximo 100 itens.
- Validation: Os sete testes pytest passaram.

## Tasks
| # | Task | Source file | Status |
|---|---|---|---|
| 1 | Adicione a função de lista em secretary_mcp/agenda.py. | implementation.md | Done |
| 2 | Registre a ferramenta listar_agenda no servidor MCP. | implementation.md | Done |
| 3 | Recuse uma janela maior que 31 dias. | implementation.md | Done |
| 4 | Recuse uma data sem fuso. | implementation.md | Done |
| 5 | Leia os itens que cruzam a janela, no máximo 100 linhas. | implementation.md | Done |
| 6 | Ordene as linhas da mais cedo para a mais tarde. | implementation.md | Done |
| 7 | Devolva o id, o título, o início e o fim de cada linha. | implementation.md | Done |
| 8 | Devolva uma lista vazia quando nenhum item cruza a janela. | implementation.md | Done |
| 9 | Escreva sete testes com pytest-asyncio. | implementation.md | Done |

## Big picture
| Step | Source file | Status |
|---|---|---|
| What and why | specification.md | Done |
| How and tests | implementation.md | Done |
| Delivery check | validation.md | Done |

## Next action
A feature 4 está pronta. A próxima feature é Ligar uma tarefa a um horário da agenda.
