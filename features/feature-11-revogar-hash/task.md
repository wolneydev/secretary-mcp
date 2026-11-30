# Task: Revogar um hash

## Summary
- Specification: O painel revoga um hash filho pelo nome.
- Implementation: A linha permanece e o campo revogado fica verdadeiro.
- Validation: Os sete testes pytest passaram.

## Tasks
| # | Task | Source file | Status |
|---|---|---|---|
| 1 | Recuse a revogação sem o hash pai. | implementation.md | Done |
| 2 | Recuse um nome vazio ou um nome que não existe em chave_acesso. | implementation.md | Done |
| 3 | Marque revogado igual a verdadeiro para o nome pedido. | implementation.md | Done |
| 4 | Recuse uma segunda revogação do mesmo nome. | implementation.md | Done |
| 5 | Recuse o hash revogado na chamada MCP. | implementation.md | Done |
| 6 | Não crie linha para o hash pai e não revogue esse valor. | implementation.md | Done |
| 7 | Escreva sete testes com pytest-asyncio. | implementation.md | Done |

## Big picture
| Step | Source file | Status |
|---|---|---|
| What and why | specification.md | Done |
| How and tests | implementation.md | Done |
| Delivery check | validation.md | Done |

## Next action
A feature 11 está pronta. A próxima feature sem execução é Entrar no painel com o hash admin.
