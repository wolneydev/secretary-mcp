# Validation: Excluir um item da agenda

## Acceptance criteria check
- [x] Uma chamada com um id existente apaga a linha e devolve o id.
- [x] Uma chamada com um id inexistente devolve um erro e não apaga linha.
- [x] A exclusão remove a linha da tabela item_agenda. A exclusão não inativa o item.
- [x] A exclusão apaga os vínculos do item na tabela tarefa_agenda.
- [x] A exclusão não apaga a tarefa ligada ao item.
- [x] A chamada termina em menos de 500 ms.

## Tests executed
| Test | Command | Result | Date |
|---|---|---|---|
| test_exclui_item | pytest tests/test_excluir_item_agenda.py | Passed | 2026-11-30 |
| test_recusa_id_inexistente | pytest tests/test_excluir_item_agenda.py | Passed | 2026-11-30 |
| test_apaga_vinculo | pytest tests/test_excluir_item_agenda.py | Passed | 2026-11-30 |
| test_mantem_tarefa | pytest tests/test_excluir_item_agenda.py | Passed | 2026-11-30 |
| test_chamada_termina_em_500_ms | pytest tests/test_excluir_item_agenda.py | Passed | 2026-11-30 |

## Delivery check
- [x] Todos os testes passam.
- [x] Todos os critérios de aceitação passam.

## Accepted by
O dono do projeto

## Decision
Passed
