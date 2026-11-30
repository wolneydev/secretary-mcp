# Validation: Listar hashes

## Acceptance criteria check
- [x] Uma chamada sem o hash pai devolve um erro e não lê a lista.
- [x] Cada item traz o nome, a data de criação e se está revogado.
- [x] A lista não traz o segredo nem o SHA-256.
- [x] A primeira linha da lista é a mais nova.
- [x] O painel devolve uma lista vazia quando chave_acesso não tem linha.
- [x] A lista traz no máximo 100 linhas.
- [x] A chamada termina em menos de 500 ms.

## Tests executed
| Test | Command | Result | Date |
|---|---|---|---|
| test_recusa_sem_hash_pai | pytest tests/test_listar_hashes.py | Passed | 2026-11-30 |
| test_item_traz_campos | pytest tests/test_listar_hashes.py | Passed | 2026-11-30 |
| test_lista_nao_traz_segredo | pytest tests/test_listar_hashes.py | Passed | 2026-11-30 |
| test_primeira_linha_e_a_mais_nova | pytest tests/test_listar_hashes.py | Passed | 2026-11-30 |
| test_lista_vazia | pytest tests/test_listar_hashes.py | Passed | 2026-11-30 |
| test_limita_a_100_hashes | pytest tests/test_listar_hashes.py | Passed | 2026-11-30 |
| test_chamada_termina_em_500_ms | pytest tests/test_listar_hashes.py | Passed | 2026-11-30 |

## Delivery check
- [x] Todos os testes passam.
- [x] Todos os critérios de aceitação passam.

## Accepted by
O dono do projeto

## Decision
Passed
