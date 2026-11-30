# Implementation: Revogar um hash

## Approach
O painel recebe POST /revogar com o campo nome.
O painel marca revogado igual a verdadeiro na linha do nome.
A checagem do MCP recusa esse hash na chamada seguinte.
Nome inexistente ou já revogado devolve erro e não altera a linha.

## Steps
1. Recuse a revogação sem o hash pai.
2. Recuse um nome vazio ou um nome que não existe em chave_acesso.
3. Marque revogado igual a verdadeiro para o nome pedido.
4. Recuse uma segunda revogação do mesmo nome.
5. Recuse o hash revogado na chamada MCP.
6. Não crie linha para o hash pai e não revogue esse valor.
7. Escreva sete testes com pytest-asyncio.

## Files to change
- secretary_mcp/painel.py
- secretary_mcp/auth.py
- tests/test_revogar_hash.py

## Tests
| Test | Type | Expected result |
|---|---|---|
| test_recusa_sem_hash_pai | integração | A chamada devolve erro e o PostgreSQL não muda. |
| test_revoga_pelo_nome | integração | A linha fica com revogado igual a verdadeiro. |
| test_hash_revogado_nao_abre_mcp | integração | A chamada MCP devolve erro. |
| test_recusa_nome_inexistente | integração | A chamada devolve erro e o PostgreSQL não muda. |
| test_recusa_segunda_revogacao | integração | A chamada devolve erro e a linha não muda. |
| test_nao_revoga_hash_pai | integração | O hash pai continua abrindo o MCP. |
| test_chamada_termina_em_500_ms | integração | A chamada termina em menos de 500 ms. |

## Risks
| Risk | Action |
|---|---|
| A tabela chave_acesso ainda não existe. | Execute as features 8 e 9 antes desta. |
| A revogação apaga o nome. | A ferramenta atualiza revogado e mantém a linha. |
| A primeira conexão torna a chamada lenta. | O teste abre a conexão antes de medir os 500 ms. |
