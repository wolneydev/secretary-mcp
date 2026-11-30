# Specification: Listar a agenda

## What
A ferramenta listar_agenda devolve os itens que cruzam a janela pedida.
Cada item traz o id, o título, o início e o fim.

## Why
Claude e Codex leem a agenda no mesmo PostgreSQL das tarefas.
A pessoa vê o horário no mesmo lugar da tarefa.

## Users
Claude usa a ferramenta listar_agenda.
Codex usa a ferramenta listar_agenda.

## Acceptance criteria
- [x] A ferramenta devolve cada item que cruza a janela pedida.
- [x] A ferramenta devolve uma lista vazia quando nenhum item cruza a janela.
- [x] Cada item traz o id, o título, o início e o fim.
- [x] Uma janela maior que 31 dias devolve um erro e não lê a tabela.
- [x] Uma data sem fuso devolve um erro e não lê a tabela.
- [x] A primeira linha da lista tem o início mais cedo.
- [x] A chamada termina em menos de 500 ms.

## Out of scope
A ferramenta não cria um item da agenda.
A ferramenta não lê tarefas.
A ferramenta não devolve mais de 100 itens.
O aplicativo móvel fica fora do escopo.

## Assumptions
- O nome da ferramenta é listar_agenda.
- A chamada envia o início e o fim da janela.
- A janela tem no máximo 31 dias.
- O item cruza a janela quando o início do item é anterior ao fim da janela.
- O fim do item é posterior ao início da janela.
- A lista vem em ordem de início, da mais cedo para a mais tarde.
- A lista traz no máximo 100 itens.
- A ferramenta entra no servidor MCP da porta 18080.
- Os testes desfazem a transação no fim.
- O teste de tempo abre a conexão antes de medir a chamada.
