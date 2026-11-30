# Implementation: Gerar um hash com nome único

## Approach
O painel HTML na porta 18081 exige o hash pai.
O painel lê Authorization com o prefixo Bearer.
O valor tem de ser igual a PARENT_HASH.
A geração valida o nome, grava o SHA-256 e mostra o segredo uma vez.
A resposta de sucesso é HTML 200.
A resposta de erro é HTML 400.
Nome inválido ou repetido devolve erro e não grava linha.

## Steps
1. Exponha o painel HTML na porta 18081.
2. Recuse a geração sem o hash pai.
3. Recuse um nome vazio.
4. Recuse um nome com mais de 80 caracteres.
5. Recuse um nome que já existe em chave_acesso.
6. Grave o nome e o SHA-256 do segredo.
7. Mostre o segredo uma vez na resposta.
8. Escreva seis testes com pytest-asyncio.

## Files to change
- secretary_mcp/painel.py
- secretary_mcp/server.py
- secretary_mcp/__main__.py
- tests/test_gerar_hash.py

## Tests
| Test | Type | Expected result |
|---|---|---|
| test_recusa_sem_hash_pai | integração | A chamada devolve erro e o PostgreSQL não ganha linha. |
| test_gera_hash_com_nome | integração | A resposta mostra o segredo uma vez e a linha guarda o SHA-256. |
| test_recusa_nome_vazio | integração | A chamada devolve erro e o PostgreSQL não ganha linha. |
| test_recusa_nome_longo | integração | A chamada devolve erro e o PostgreSQL não ganha linha. |
| test_recusa_nome_repetido | integração | A chamada devolve erro e o PostgreSQL não ganha linha. |
| test_chamada_termina_em_500_ms | integração | A chamada termina em menos de 500 ms. |

## Risks
| Risk | Action |
|---|---|
| A tabela chave_acesso ainda não existe. | Execute a feature Exigir hash para conectar ao MCP antes desta. |
| A resposta guarda o segredo no PostgreSQL. | A linha guarda só o SHA-256. |
| A primeira conexão torna a chamada lenta. | O teste abre a conexão antes de medir os 500 ms. |
