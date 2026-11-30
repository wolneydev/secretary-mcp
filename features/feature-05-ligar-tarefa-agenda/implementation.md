# Implementation: Ligar uma tarefa a um horário da agenda

## Approach
A ferramenta ligar_tarefa_agenda grava uma linha na tabela tarefa_agenda.
A chave tarefa_id impede dois itens para a mesma tarefa.
Uma chamada nova substitui o item_id da mesma tarefa.

## Steps
1. Crie a tabela tarefa_agenda no PostgreSQL.
2. Registre a ferramenta ligar_tarefa_agenda no servidor MCP.
3. Recuse a chamada quando a tarefa não existe.
4. Recuse a chamada quando o item não existe.
5. Grave o par tarefa_id e item_id.
6. Substitua o item quando a tarefa já tem vínculo.
7. Devolva o id da tarefa e o id do item.
8. Escreva quatro testes com pytest-asyncio.

## Files to change
- secretary_mcp/db.py
- secretary_mcp/server.py
- secretary_mcp/vinculo.py
- tests/test_ligar_tarefa_agenda.py

## Tests
| Test | Type | Expected result |
|---|---|---|
| test_grava_vinculo | integração | A resposta traz os dois ids e o PostgreSQL tem uma linha. |
| test_recusa_id_inexistente | integração | A chamada devolve erro e o PostgreSQL não ganha linha. |
| test_substitui_item_anterior | integração | A tarefa fica com o item da segunda chamada. |
| test_chamada_termina_em_500_ms | integração | A chamada termina em menos de 500 ms. |

## Risks
| Risk | Action |
|---|---|
| A tabela tarefa ou item_agenda não existe. | Execute as funcionalidades de criação antes desta. |
| A tarefa já tem vínculo. | A ferramenta substitui o item e mantém uma linha. |
| A primeira conexão torna a chamada lenta. | O teste abre a conexão antes de medir os 500 ms. |
