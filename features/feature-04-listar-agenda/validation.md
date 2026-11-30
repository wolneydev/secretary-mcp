# Validation: Listar a agenda

## Acceptance criteria check
- [x] A ferramenta devolve cada item que cruza a janela pedida.
- [x] A ferramenta devolve uma lista vazia quando nenhum item cruza a janela.
- [x] Cada item traz o id, o título, o início e o fim.
- [x] Uma janela maior que 31 dias devolve um erro e não lê a tabela.
- [x] Uma data sem fuso devolve um erro e não lê a tabela.
- [x] A primeira linha da lista tem o início mais cedo.
- [x] A chamada termina em menos de 500 ms.

## Tests executed
| Test | Command | Result | Date |
|---|---|---|---|
| test_devolve_itens_da_janela | pytest tests/test_listar_agenda.py | Passed | 2026-11-30 |
| test_lista_vazia | pytest tests/test_listar_agenda.py | Passed | 2026-11-30 |
| test_item_traz_campos | pytest tests/test_listar_agenda.py | Passed | 2026-11-30 |
| test_recusa_janela_longa | pytest tests/test_listar_agenda.py | Passed | 2026-11-30 |
| test_recusa_data_sem_fuso | pytest tests/test_listar_agenda.py | Passed | 2026-11-30 |
| test_primeira_linha_e_a_mais_cedo | pytest tests/test_listar_agenda.py | Passed | 2026-11-30 |
| test_chamada_termina_em_500_ms | pytest tests/test_listar_agenda.py | Passed | 2026-11-30 |

## Delivery check
- [x] Todos os testes passam.
- [x] Todos os critérios de aceitação passam.

## Accepted by
O dono do projeto

## Decision
Passed
