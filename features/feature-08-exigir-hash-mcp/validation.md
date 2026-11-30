# Validation: Exigir hash para conectar ao MCP

## Acceptance criteria check
- [x] O servidor não sobe sem PARENT_HASH.
- [x] Uma chamada com o hash pai executa a ferramenta.
- [x] Uma chamada com um hash filho ativo executa a ferramenta.
- [x] Uma chamada sem segredo devolve um erro e não altera o PostgreSQL.
- [x] Uma chamada com segredo errado devolve um erro e não altera o PostgreSQL.
- [x] Uma chamada com hash revogado devolve um erro e não altera o PostgreSQL.
- [x] A chamada autorizada termina em menos de 500 ms.

## Tests executed
| Test | Command | Result | Date |
|---|---|---|---|
| test_recusa_subida_sem_parent_hash | pytest tests/test_exigir_hash.py | Passed | 2026-11-30 |
| test_hash_pai_abre_ferramenta | pytest tests/test_exigir_hash.py | Passed | 2026-11-30 |
| test_hash_filho_ativo_abre_ferramenta | pytest tests/test_exigir_hash.py | Passed | 2026-11-30 |
| test_recusa_segredo_ausente | pytest tests/test_exigir_hash.py | Passed | 2026-11-30 |
| test_recusa_segredo_errado | pytest tests/test_exigir_hash.py | Passed | 2026-11-30 |
| test_recusa_hash_revogado | pytest tests/test_exigir_hash.py | Passed | 2026-11-30 |
| test_chamada_termina_em_500_ms | pytest tests/test_exigir_hash.py | Passed | 2026-11-30 |

## Delivery check
- [x] Todos os testes passam.
- [x] Todos os critérios de aceitação passam.

## Accepted by
O dono do projeto

## Decision
Passed
