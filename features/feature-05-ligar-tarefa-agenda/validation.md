# Validation: Ligar uma tarefa a um horário da agenda

## Acceptance criteria check
- [x] Uma tarefa existente e um item existente gravam o vínculo e devolvem os dois ids.
- [x] Um id inexistente devolve um erro e não grava vínculo.
- [x] Uma segunda chamada para a mesma tarefa troca o item anterior.
- [x] A chamada termina em menos de 500 ms.

## Tests executed
| Test | Command | Result | Date |
|---|---|---|---|
| test_grava_vinculo | pytest tests/test_ligar_tarefa_agenda.py | Passed | 2026-11-30 |
| test_recusa_id_inexistente | pytest tests/test_ligar_tarefa_agenda.py | Passed | 2026-11-30 |
| test_substitui_item_anterior | pytest tests/test_ligar_tarefa_agenda.py | Passed | 2026-11-30 |
| test_chamada_termina_em_500_ms | pytest tests/test_ligar_tarefa_agenda.py | Passed | 2026-11-30 |

## Delivery check
- [x] Todos os testes passam.
- [x] Todos os critérios de aceitação passam.

## Accepted by
O dono do projeto

## Decision
Passed
