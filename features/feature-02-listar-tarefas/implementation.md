# Implementation: Listar tarefas

## Approach
A ferramenta listar_tarefas lê a tabela tarefa com asyncpg.
A consulta ordena por criada_em e limita o resultado a 100 linhas.
A ferramenta entra no mesmo servidor MCP.

## Steps
1. Adicione a função de lista em secretary_mcp/tarefas.py.
2. Registre a ferramenta listar_tarefas no servidor MCP.
3. Leia no máximo 100 linhas da tabela tarefa.
4. Ordene as linhas da mais nova para a mais antiga.
5. Devolva o id, o título e o campo feita de cada linha.
6. Devolva uma lista vazia quando a tabela não tem linha.
7. Escreva seis testes com pytest-asyncio.

## Files to change
- secretary_mcp/tarefas.py
- secretary_mcp/server.py
- tests/test_listar_tarefas.py

## Tests
| Test | Type | Expected result |
|---|---|---|
| test_devolve_ate_100_tarefas | integração | A resposta traz cada tarefa quando a tabela tem até 100 linhas. |
| test_limita_a_100_tarefas | integração | A resposta traz 100 tarefas quando a tabela tem 101 linhas. |
| test_primeira_tarefa_e_a_mais_nova | integração | A primeira tarefa da lista tem a maior data criada_em. |
| test_lista_vazia | integração | A resposta é uma lista vazia. |
| test_item_traz_campos | integração | Cada item traz o id, o título e o campo feita. |
| test_chamada_termina_em_500_ms | integração | A chamada termina em menos de 500 ms. |

## Risks
| Risk | Action |
|---|---|
| A tabela tarefa ainda não existe. | Execute a funcionalidade Criar uma tarefa antes desta. |
| A lista de 101 linhas passa de 500 ms. | A consulta pede só 100 linhas ao PostgreSQL. |
| A primeira conexão torna a chamada lenta. | O teste abre a conexão antes de medir os 500 ms. |
