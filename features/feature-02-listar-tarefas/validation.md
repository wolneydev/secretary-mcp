# Validation: Listar tarefas

## Acceptance criteria check
- [x] A ferramenta devolve cada tarefa quando a tabela tem até 100 tarefas.
- [x] A ferramenta devolve 100 tarefas quando a tabela tem mais de 100 tarefas.
- [x] A primeira tarefa da lista é a mais nova.
- [x] A ferramenta devolve uma lista vazia quando o PostgreSQL não tem tarefa.
- [x] Cada item traz o id, o título e o campo feita.
- [x] A chamada termina em menos de 500 ms.

## Tests executed
| Test | Command | Result | Date |
|---|---|---|---|
| test_devolve_ate_100_tarefas | pytest tests/test_listar_tarefas.py | Passed | 2026-11-30 |
| test_limita_a_100_tarefas | pytest tests/test_listar_tarefas.py | Passed | 2026-11-30 |
| test_primeira_tarefa_e_a_mais_nova | pytest tests/test_listar_tarefas.py | Passed | 2026-11-30 |
| test_lista_vazia | pytest tests/test_listar_tarefas.py | Passed | 2026-11-30 |
| test_item_traz_campos | pytest tests/test_listar_tarefas.py | Passed | 2026-11-30 |
| test_chamada_termina_em_500_ms | pytest tests/test_listar_tarefas.py | Passed | 2026-11-30 |

## Delivery check
- [x] Todos os testes passam.
- [x] Todos os critérios de aceitação passam.

## Accepted by
O dono do projeto

## Decision
Passed
