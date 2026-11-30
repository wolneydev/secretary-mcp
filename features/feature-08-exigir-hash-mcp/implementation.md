# Implementation: Exigir hash para conectar ao MCP

## Approach
A checagem lê PARENT_HASH antes de subir o servidor.
A chamada compara o segredo com o hash pai ou com um hash filho ativo.
Segredo inválido devolve erro e não executa a ferramenta.

## Steps
1. Leia PARENT_HASH do ambiente e recuse a subida sem essa variável.
2. Crie a tabela chave_acesso com nome, sha256, revogado e criada_em.
3. Compare o segredo do cabeçalho Authorization com o hash pai na execução da ferramenta.
4. Compare o SHA-256 do segredo com um hash filho ativo na execução da ferramenta.
5. Recuse segredo ausente, errado ou revogado.
6. Não execute a ferramenta quando a checagem falha. O initialize segue sem hash.
7. Escreva sete testes com pytest-asyncio.

## Files to change
- secretary_mcp/db.py
- secretary_mcp/auth.py
- secretary_mcp/server.py
- tests/test_exigir_hash.py
- tests/conftest.py
- docker-compose.yml
- .env.example
- .gitignore

## Tests
| Test | Type | Expected result |
|---|---|---|
| test_recusa_subida_sem_parent_hash | integração | O servidor não sobe sem PARENT_HASH. |
| test_hash_pai_abre_ferramenta | integração | A ferramenta executa com o hash pai. |
| test_hash_filho_ativo_abre_ferramenta | integração | A ferramenta executa com um hash filho ativo. |
| test_recusa_segredo_ausente | integração | A chamada devolve erro e o PostgreSQL não muda. |
| test_recusa_segredo_errado | integração | A chamada devolve erro e o PostgreSQL não muda. |
| test_recusa_hash_revogado | integração | A chamada devolve erro e o PostgreSQL não muda. |
| test_chamada_termina_em_500_ms | integração | A chamada autorizada termina em menos de 500 ms. |

## Risks
| Risk | Action |
|---|---|
| PARENT_HASH está ausente. | O servidor não sobe. |
| O segredo aparece em log. | A checagem não grava o segredo. |
| A tabela chave_acesso ainda não existe. | A subida cria a tabela antes da primeira chamada. |
| A primeira conexão torna a chamada lenta. | O teste abre a conexão antes de medir os 500 ms. |
