# Task: Listar hashes

## Summary
- Specification: O painel lista os hashes filhos sem o segredo.
- Implementation: A consulta ordena por criada_em e limita o resultado a 100 linhas.
- Validation: Os sete testes pytest passaram.

## Tasks
| # | Task | Source file | Status |
|---|---|---|---|
| 1 | Recuse a lista sem o hash pai. | implementation.md | Done |
| 2 | Leia no máximo 100 linhas da tabela chave_acesso. | implementation.md | Done |
| 3 | Ordene as linhas da mais nova para a mais antiga. | implementation.md | Done |
| 4 | Devolva o nome, a data de criação e o campo revogado. | implementation.md | Done |
| 5 | Não devolva o segredo nem o SHA-256. | implementation.md | Done |
| 6 | Devolva uma lista vazia quando a tabela não tem linha. | implementation.md | Done |
| 7 | Escreva sete testes com pytest-asyncio. | implementation.md | Done |

## Big picture
| Step | Source file | Status |
|---|---|---|
| What and why | specification.md | Done |
| How and tests | implementation.md | Done |
| Delivery check | validation.md | Done |

## Next action
A feature 10 está pronta. A próxima feature é Revogar um hash. Essa feature ainda espera revisão.
