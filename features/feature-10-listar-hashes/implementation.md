# Implementation: Listar hashes

## Approach
O painel lê a tabela chave_acesso com asyncpg.
O painel lê Authorization com o prefixo Bearer.
O valor tem de ser igual a PARENT_HASH.
A consulta ordena por criada_em e limita o resultado a 100 linhas.
A resposta de sucesso é HTML 200.
A resposta de erro é HTML 400.
A resposta traz o nome, a data de criação e o campo revogado.

## Steps
1. Recuse a lista sem o hash pai.
2. Leia no máximo 100 linhas da tabela chave_acesso.
3. Ordene as linhas da mais nova para a mais antiga.
4. Devolva o nome, a data de criação e o campo revogado.
5. Não devolva o segredo nem o SHA-256.
6. Devolva uma lista vazia quando a tabela não tem linha.
7. Escreva sete testes com pytest-asyncio.

## Files to change
- secretary_mcp/painel.py
- tests/test_listar_hashes.py

## Tests
| Test | Type | Expected result |
|---|---|---|
| test_recusa_sem_hash_pai | integração | A chamada devolve erro e não lê a lista. |
| test_item_traz_campos | integração | Cada item traz o nome, a data de criação e o campo revogado. |
| test_lista_nao_traz_segredo | integração | A resposta não traz o segredo nem o SHA-256. |
| test_primeira_linha_e_a_mais_nova | integração | A primeira linha tem a maior data criada_em. |
| test_lista_vazia | integração | A resposta é uma lista vazia. |
| test_limita_a_100_hashes | integração | A resposta traz 100 linhas quando a tabela tem 101 linhas. |
| test_chamada_termina_em_500_ms | integração | A chamada termina em menos de 500 ms. |

## Risks
| Risk | Action |
|---|---|
| A tabela chave_acesso ainda não existe. | Execute a feature Gerar um hash com nome único antes desta. |
| A lista de 101 linhas passa de 500 ms. | A consulta pede só 100 linhas ao PostgreSQL. |
| A primeira conexão torna a chamada lenta. | O teste abre a conexão antes de medir os 500 ms. |
