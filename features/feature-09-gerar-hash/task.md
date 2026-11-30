# Task: Gerar um hash com nome único

## Summary
- Specification: O painel gera um hash filho com um nome único.
- Implementation: A geração grava o SHA-256 e mostra o segredo uma vez.
- Validation: Os seis testes pytest passaram.

## Tasks
| # | Task | Source file | Status |
|---|---|---|---|
| 1 | Exponha o painel HTML na porta 18081. | implementation.md | Done |
| 2 | Recuse a geração sem o hash pai. | implementation.md | Done |
| 3 | Recuse um nome vazio. | implementation.md | Done |
| 4 | Recuse um nome com mais de 80 caracteres. | implementation.md | Done |
| 5 | Recuse um nome que já existe em chave_acesso. | implementation.md | Done |
| 6 | Grave o nome e o SHA-256 do segredo. | implementation.md | Done |
| 7 | Mostre o segredo uma vez na resposta. | implementation.md | Done |
| 8 | Escreva seis testes com pytest-asyncio. | implementation.md | Done |

## Big picture
| Step | Source file | Status |
|---|---|---|
| What and why | specification.md | Done |
| How and tests | implementation.md | Done |
| Delivery check | validation.md | Done |

## Next action
A feature 9 está pronta. A próxima feature é Listar hashes. Essa feature ainda espera revisão.
