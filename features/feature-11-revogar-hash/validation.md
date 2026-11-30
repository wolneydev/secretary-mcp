# Validation: Revogar um hash

## Acceptance criteria check
- [x] Uma chamada sem o hash pai devolve um erro e não altera a linha.
- [x] O painel com o hash pai revoga o hash pelo nome.
- [x] O hash revogado não abre o MCP.
- [x] Um nome inexistente devolve um erro e não altera o PostgreSQL.
- [x] Uma segunda revogação devolve um erro e não altera a linha.
- [x] O painel não revoga o hash pai.
- [x] A chamada termina em menos de 500 ms.

## Tests executed
| Test | Command | Result | Date |
|---|---|---|---|
| test_recusa_sem_hash_pai | pytest tests/test_revogar_hash.py | Passed | 2026-11-30 |
| test_revoga_pelo_nome | pytest tests/test_revogar_hash.py | Passed | 2026-11-30 |
| test_hash_revogado_nao_abre_mcp | pytest tests/test_revogar_hash.py | Passed | 2026-11-30 |
| test_recusa_nome_inexistente | pytest tests/test_revogar_hash.py | Passed | 2026-11-30 |
| test_recusa_segunda_revogacao | pytest tests/test_revogar_hash.py | Passed | 2026-11-30 |
| test_nao_revoga_hash_pai | pytest tests/test_revogar_hash.py | Passed | 2026-11-30 |
| test_chamada_termina_em_500_ms | pytest tests/test_revogar_hash.py | Passed | 2026-11-30 |

## Delivery check
- [x] Todos os testes passam.
- [x] Todos os critérios de aceitação passam.

## Accepted by
O dono do projeto

## Decision
Passed
