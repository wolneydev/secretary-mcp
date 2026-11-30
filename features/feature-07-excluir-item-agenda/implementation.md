# Implementation: Excluir um item da agenda

## Approach
A ferramenta excluir_item_agenda apaga a linha na tabela item_agenda com asyncpg.
O PostgreSQL remove o vínculo em tarefa_agenda com ON DELETE CASCADE.
A ferramenta devolve erro quando o id não existe. A tarefa ligada permanece.

## Steps
1. Garanta ON DELETE CASCADE de tarefa_agenda para item_agenda.
2. Adicione a função de exclusão em secretary_mcp/agenda.py.
3. Registre a ferramenta excluir_item_agenda no servidor MCP.
4. Recuse um id inexistente.
5. Apague a linha da tabela item_agenda.
6. Devolva o id apagado.
7. Escreva cinco testes com pytest-asyncio.

## Files to change
- secretary_mcp/db.py
- secretary_mcp/agenda.py
- secretary_mcp/server.py
- tests/test_excluir_item_agenda.py

## Tests
| Test | Type | Expected result |
|---|---|---|
| test_exclui_item | integração | A linha some da tabela item_agenda e a resposta traz o id. |
| test_recusa_id_inexistente | integração | A chamada devolve erro e o PostgreSQL não perde linha. |
| test_apaga_vinculo | integração | A linha some de tarefa_agenda. |
| test_mantem_tarefa | integração | A tarefa ligada permanece na tabela tarefa. |
| test_chamada_termina_em_500_ms | integração | A chamada termina em menos de 500 ms. |

## Risks
| Risk | Action |
|---|---|
| O item tem vínculo. | O PostgreSQL apaga o vínculo com CASCADE. A tarefa permanece. |
| A tabela tarefa_agenda ainda não existe. | Execute a funcionalidade Ligar uma tarefa a um horário da agenda antes desta. |
| A primeira conexão torna a chamada lenta. | O teste abre a conexão antes de medir os 500 ms. |
