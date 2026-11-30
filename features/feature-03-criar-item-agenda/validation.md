# Validation: Criar um item da agenda

## Acceptance criteria check
- [x] Um título de 1 a 200 caracteres e um fim posterior ao início criam uma linha e devolvem o id.
- [x] Um fim anterior ao início devolve um erro e não cria linha.
- [x] Um título vazio devolve um erro e não cria linha.
- [x] Um título com mais de 200 caracteres devolve um erro e não cria linha.
- [x] Uma data sem fuso devolve um erro e não cria linha.
- [x] A chamada termina em menos de 500 ms.

## Tests executed
| Test | Command | Result | Date |
|---|---|---|---|
| test_cria_item_valido | pytest tests/test_criar_item_agenda.py | Passed | 2026-11-30 |
| test_recusa_fim_anterior | pytest tests/test_criar_item_agenda.py | Passed | 2026-11-30 |
| test_recusa_titulo_vazio | pytest tests/test_criar_item_agenda.py | Passed | 2026-11-30 |
| test_recusa_titulo_longo | pytest tests/test_criar_item_agenda.py | Passed | 2026-11-30 |
| test_recusa_data_sem_fuso | pytest tests/test_criar_item_agenda.py | Passed | 2026-11-30 |
| test_chamada_termina_em_500_ms | pytest tests/test_criar_item_agenda.py | Passed | 2026-11-30 |

## Delivery check
- [x] Todos os testes passam.
- [x] Todos os critérios de aceitação passam.

## Accepted by
O dono do projeto

## Decision
Passed
