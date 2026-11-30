# Task: Entrar no painel com o hash admin

## Summary
- Specification: O administrador entra em /admin com o hash pai num campo.
- Implementation: O cookie painel_admin libera a lista e a criação nessa URL.
- Validation: Os nove testes pytest passaram.

## Tasks
| # | Task | Source file | Status |
|---|---|---|---|
| 1 | Mostre só o campo hash em GET /admin sem cookie válido. | implementation.md | Done |
| 2 | Recuse um campo vazio ou um hash diferente de PARENT_HASH. | implementation.md | Done |
| 3 | Grave o cookie painel_admin quando o hash confere. | implementation.md | Done |
| 4 | Mostre o formulário de nome e a lista em GET /admin com cookie válido. | implementation.md | Done |
| 5 | Recuse POST /admin/gerar sem cookie válido. | implementation.md | Done |
| 6 | Grave o hash filho quando o cookie confere. | implementation.md | Done |
| 7 | Responda 404 em GET /. | implementation.md | Done |
| 8 | Escreva nove testes com pytest-asyncio. | implementation.md | Done |

## Big picture
| Step | Source file | Status |
|---|---|---|
| What and why | specification.md | Done |
| How and tests | implementation.md | Done |
| Delivery check | validation.md | Done |

## Next action
A feature 12 está pronta. Não há feature pendente de execução.
