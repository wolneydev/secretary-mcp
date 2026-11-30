# Task: Exigir hash para conectar ao MCP

## Summary
- Specification: O MCP só executa uma ferramenta com um hash válido.
- Implementation: A checagem compara o segredo com o hash pai ou com um hash filho ativo.
- Validation: Os sete testes pytest passaram.

## Tasks
| # | Task | Source file | Status |
|---|---|---|---|
| 1 | Leia PARENT_HASH do ambiente e recuse a subida sem essa variável. | implementation.md | Done |
| 2 | Crie a tabela chave_acesso com nome, sha256, revogado e criada_em. | implementation.md | Done |
| 3 | Compare o segredo do cabeçalho Authorization com o hash pai na execução da ferramenta. | implementation.md | Done |
| 4 | Compare o SHA-256 do segredo com um hash filho ativo na execução da ferramenta. | implementation.md | Done |
| 5 | Recuse segredo ausente, errado ou revogado. | implementation.md | Done |
| 6 | Não execute a ferramenta quando a checagem falha. | implementation.md | Done |
| 7 | Escreva sete testes com pytest-asyncio. | implementation.md | Done |

## Big picture
| Step | Source file | Status |
|---|---|---|
| What and why | specification.md | Done |
| How and tests | implementation.md | Done |
| Delivery check | validation.md | Done |

## Next action
A feature 8 está pronta. A próxima feature é Gerar um hash com nome único. Essa feature ainda espera revisão.
