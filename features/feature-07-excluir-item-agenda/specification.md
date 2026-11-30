# Specification: Excluir um item da agenda

## What
A ferramenta excluir_item_agenda apaga um item da agenda no PostgreSQL.
A resposta traz o id apagado.

## Why
Claude e Codex removem o horário no mesmo PostgreSQL das tarefas.
A pessoa não deixa o item no banco depois de descartá-lo.

## Users
Claude usa a ferramenta excluir_item_agenda.
Codex usa a ferramenta excluir_item_agenda.

## Acceptance criteria
- [x] Uma chamada com um id existente apaga a linha e devolve o id.
- [x] Uma chamada com um id inexistente devolve um erro e não apaga linha.
- [x] A exclusão remove a linha da tabela item_agenda. A exclusão não inativa o item.
- [x] A exclusão apaga os vínculos do item na tabela tarefa_agenda.
- [x] A exclusão não apaga a tarefa ligada ao item.
- [x] A chamada termina em menos de 500 ms.

## Out of scope
A ferramenta não lista a agenda.
A ferramenta não cria um item da agenda.
A ferramenta não inativa um item.
A ferramenta não apaga uma tarefa.
O aplicativo móvel fica fora do escopo.

## Assumptions
- O nome da ferramenta é excluir_item_agenda.
- A exclusão é um DELETE no PostgreSQL.
- A tabela se chama item_agenda.
- O PostgreSQL apaga o vínculo em tarefa_agenda quando o item some.
- A tarefa ligada permanece na tabela tarefa.
- A ferramenta entra no servidor MCP da porta 18080.
- Os testes leem a tabela na mesma transação e depois desfazem a transação.
- O teste de tempo abre a conexão antes de medir a chamada.
