# Implementation: Listar a agenda

## Approach
A ferramenta listar_agenda lê a tabela item_agenda com asyncpg.
A consulta devolve só os itens que cruzam a janela.
A lista tem no máximo 100 itens e segue a ordem de início.

## Steps
1. Adicione a função de lista em secretary_mcp/agenda.py.
2. Registre a ferramenta listar_agenda no servidor MCP.
3. Recuse uma janela maior que 31 dias.
4. Recuse uma data sem fuso.
5. Leia os itens que cruzam a janela, no máximo 100 linhas.
6. Ordene as linhas da mais cedo para a mais tarde.
7. Devolva o id, o título, o início e o fim de cada linha.
8. Devolva uma lista vazia quando nenhum item cruza a janela.
9. Escreva sete testes com pytest-asyncio.

## Files to change
- secretary_mcp/agenda.py
- secretary_mcp/server.py
- tests/test_listar_agenda.py

## Tests
| Test | Type | Expected result |
|---|---|---|
| test_devolve_itens_da_janela | integração | A resposta traz cada item que cruza a janela. |
| test_lista_vazia | integração | A resposta é uma lista vazia. |
| test_item_traz_campos | integração | Cada item traz o id, o título, o início e o fim. |
| test_recusa_janela_longa | integração | A chamada devolve erro e não lê a tabela. |
| test_recusa_data_sem_fuso | integração | A chamada devolve erro e não lê a tabela. |
| test_primeira_linha_e_a_mais_cedo | integração | A primeira linha tem o início mais cedo. |
| test_chamada_termina_em_500_ms | integração | A chamada termina em menos de 500 ms. |

## Risks
| Risk | Action |
|---|---|
| A tabela item_agenda ainda não existe. | Execute a funcionalidade Criar um item da agenda antes desta. |
| A janela pede itens demais. | A ferramenta recusa janela maior que 31 dias. |
| A primeira conexão torna a chamada lenta. | O teste abre a conexão antes de medir os 500 ms. |
