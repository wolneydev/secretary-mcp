# Implementation: Excluir uma tarefa

## Approach
A ferramenta excluir_tarefa apaga a linha na tabela tarefa com asyncpg.
O PostgreSQL remove o vínculo em tarefa_agenda com ON DELETE CASCADE.
A ferramenta devolve erro quando o id não existe.

## Steps
1. Garanta ON DELETE CASCADE de tarefa_agenda para tarefa.
2. Adicione a função de exclusão em secretary_mcp/tarefas.py.
3. Registre a ferramenta excluir_tarefa no servidor MCP.
4. Recuse um id inexistente.
5. Apague a linha da tabela tarefa.
6. Devolva o id apagado.
7. Escreva quatro testes com pytest-asyncio.

## Files to change
- secretary_mcp/db.py
- secretary_mcp/tarefas.py
- secretary_mcp/server.py
- tests/test_excluir_tarefa.py

## Tests
| Test | Type | Expected result |
|---|---|---|
| test_exclui_tarefa | integração | A linha some da tabela tarefa e a resposta traz o id. |
| test_recusa_id_inexistente | integração | A chamada devolve erro e o PostgreSQL não perde linha. |
| test_apaga_vinculo | integração | A linha some de tarefa_agenda. O item da agenda permanece. |
| test_chamada_termina_em_500_ms | integração | A chamada termina em menos de 500 ms. |

## Risks
| Risk | Action |
|---|---|
| A tarefa tem vínculo. | O PostgreSQL apaga o vínculo com CASCADE. |
| A tabela tarefa_agenda ainda não existe. | Execute a funcionalidade Ligar uma tarefa a um horário da agenda antes desta. |
| A primeira conexão torna a chamada lenta. | O teste abre a conexão antes de medir os 500 ms. |
