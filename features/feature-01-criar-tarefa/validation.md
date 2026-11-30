# Validation: Criar uma tarefa

## Acceptance criteria check
- [x] Uma chamada com um título de 1 a 200 caracteres cria uma linha e devolve o id.
- [x] Uma chamada com um título vazio devolve um erro e não cria linha.
- [x] Uma chamada com mais de 200 caracteres devolve um erro e não cria linha.
- [x] A tarefa nova fica com feita igual a falso.
- [x] A chamada termina em menos de 500 ms.

## Tests executed
| Test | Command | Result | Date |
|---|---|---|---|
| test_cria_tarefa_com_titulo | pytest tests/test_criar_tarefa.py | Passed | 2026-11-30 |
| test_recusa_titulo_vazio | pytest tests/test_criar_tarefa.py | Passed | 2026-11-30 |
| test_recusa_titulo_longo | pytest tests/test_criar_tarefa.py | Passed | 2026-11-30 |
| test_tarefa_nova_nao_esta_feita | pytest tests/test_criar_tarefa.py | Passed | 2026-11-30 |
| test_chamada_termina_em_500_ms | pytest tests/test_criar_tarefa.py | Passed | 2026-11-30 |

## Delivery check
- [x] Todos os testes passam.
- [x] Todos os critérios de aceitação passam.

## Accepted by
O dono do projeto

## Decision
Passed
