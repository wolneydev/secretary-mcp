# Implementation: Entrar no painel com o hash admin

## Approach
GET /admin sem cookie válido mostra só o campo hash.
POST /admin compara o campo com PARENT_HASH.
O valor certo grava o cookie painel_admin e responde 303 para /admin.
GET /admin com cookie válido mostra o formulário de nome e a lista.
POST /admin/gerar exige esse cookie.
GET / deixa de servir o formulário público.

## Steps
1. Mostre só o campo hash em GET /admin sem cookie válido.
2. Recuse um campo vazio ou um hash diferente de PARENT_HASH.
3. Grave o cookie painel_admin quando o hash confere.
4. Mostre o formulário de nome e a lista em GET /admin com cookie válido.
5. Recuse POST /admin/gerar sem cookie válido.
6. Grave o hash filho quando o cookie confere.
7. Responda 404 em GET /.
8. Escreva nove testes com pytest-asyncio.

## Files to change
- secretary_mcp/painel.py
- tests/test_entrar_painel_admin.py

## Tests
| Test | Type | Expected result |
|---|---|---|
| test_admin_sem_cookie_mostra_campo | integração | A página traz o campo hash e não traz nomes da tabela. |
| test_recusa_hash_vazio | integração | A resposta é 400, sem cookie, e a lista não aparece. |
| test_recusa_hash_errado | integração | A resposta é 400, sem cookie, e a lista não aparece. |
| test_aceita_hash_pai | integração | A resposta é 303 para /admin e traz o cookie painel_admin. |
| test_lista_com_cookie_sem_segredo | integração | A página traz o nome e não traz o segredo nem o SHA-256. |
| test_recusa_gerar_sem_cookie | integração | A resposta é 400 e o PostgreSQL não muda. |
| test_gera_com_cookie | integração | A linha fica em chave_acesso e o segredo aparece uma vez. |
| test_raiz_nao_abre_painel | integração | GET / responde 404 e não traz campo nome nem campo hash. |
| test_chamada_termina_em_500_ms | integração | A chamada termina em menos de 500 ms. |

## Risks
| Risk | Action |
|---|---|
| O cookie repete o hash pai. | O valor do cookie é um HMAC, não o hash pai. |
| As rotas antigas quebram os testes 9 e 10. | /hashes e /gerar continuam com Authorization Bearer. |
| A lista vaza o segredo. | A página chama a mesma leitura da feature 10. |
