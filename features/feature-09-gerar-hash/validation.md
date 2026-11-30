# Validation: Gerar um hash com nome único

## Acceptance criteria check
- [x] Uma chamada sem o hash pai devolve um erro e não grava linha.
- [x] Um nome de 1 a 80 caracteres grava o SHA-256 e mostra o segredo uma vez.
- [x] Um nome vazio devolve um erro e não grava linha.
- [x] Um nome com mais de 80 caracteres devolve um erro e não grava linha.
- [x] Um nome repetido devolve um erro e não grava linha.
- [x] A chamada termina em menos de 500 ms.

## Tests executed
| Test | Command | Result | Date |
|---|---|---|---|
| test_recusa_sem_hash_pai | pytest tests/test_gerar_hash.py | Passed | 2026-11-30 |
| test_gera_hash_com_nome | pytest tests/test_gerar_hash.py | Passed | 2026-11-30 |
| test_recusa_nome_vazio | pytest tests/test_gerar_hash.py | Passed | 2026-11-30 |
| test_recusa_nome_longo | pytest tests/test_gerar_hash.py | Passed | 2026-11-30 |
| test_recusa_nome_repetido | pytest tests/test_gerar_hash.py | Passed | 2026-11-30 |
| test_chamada_termina_em_500_ms | pytest tests/test_gerar_hash.py | Passed | 2026-11-30 |

## Delivery check
- [x] Todos os testes passam.
- [x] Todos os critérios de aceitação passam.

## Accepted by
O dono do projeto

## Decision
Passed
