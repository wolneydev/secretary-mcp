# Validation: Entrar no painel com o hash admin

## Acceptance criteria check
- [x] GET /admin sem cookie mostra o campo hash e não mostra a lista.
- [x] Um campo vazio devolve um erro, não grava cookie e não mostra a lista.
- [x] Um hash diferente de PARENT_HASH devolve um erro, não grava cookie e não mostra a lista.
- [x] Um hash igual a PARENT_HASH grava o cookie e redireciona para /admin.
- [x] GET /admin com cookie válido mostra o formulário de nome e a lista.
- [x] Essa lista não traz o segredo nem o SHA-256.
- [x] POST /admin/gerar sem cookie devolve um erro e não grava linha.
- [x] POST /admin/gerar com cookie válido grava o hash filho.
- [x] GET / não mostra o campo nome nem o campo hash.
- [x] A chamada termina em menos de 500 ms.

## Tests executed
| Test | Command | Result | Date |
|---|---|---|---|
| test_admin_sem_cookie_mostra_campo | pytest tests/test_entrar_painel_admin.py | Passed | 2026-11-30 |
| test_recusa_hash_vazio | pytest tests/test_entrar_painel_admin.py | Passed | 2026-11-30 |
| test_recusa_hash_errado | pytest tests/test_entrar_painel_admin.py | Passed | 2026-11-30 |
| test_aceita_hash_pai | pytest tests/test_entrar_painel_admin.py | Passed | 2026-11-30 |
| test_lista_com_cookie_sem_segredo | pytest tests/test_entrar_painel_admin.py | Passed | 2026-11-30 |
| test_recusa_gerar_sem_cookie | pytest tests/test_entrar_painel_admin.py | Passed | 2026-11-30 |
| test_gera_com_cookie | pytest tests/test_entrar_painel_admin.py | Passed | 2026-11-30 |
| test_raiz_nao_abre_painel | pytest tests/test_entrar_painel_admin.py | Passed | 2026-11-30 |
| test_chamada_termina_em_500_ms | pytest tests/test_entrar_painel_admin.py | Passed | 2026-11-30 |

## Delivery check
- [x] Todos os testes passam.
- [x] Todos os critérios de aceitação passam.

## Accepted by
O dono do projeto

## Decision
Passed
