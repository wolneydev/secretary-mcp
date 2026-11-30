# Specification: Excluir uma tarefa

## What
A ferramenta excluir_tarefa apaga uma tarefa no PostgreSQL.
A resposta traz o id apagado.

## Why
Claude e Codex removem a tarefa no mesmo PostgreSQL da agenda.
A pessoa não deixa a tarefa no banco depois de descartá-la.

## Users
Claude usa a ferramenta excluir_tarefa.
Codex usa a ferramenta excluir_tarefa.

## Acceptance criteria
- [x] Uma chamada com um id existente apaga a linha e devolve o id.
- [x] Uma chamada com um id inexistente devolve um erro e não apaga linha.
- [x] A exclusão remove a linha da tabela tarefa. A exclusão não inativa a tarefa.
- [x] A exclusão apaga o vínculo da tarefa na tabela tarefa_agenda.
- [x] A chamada termina em menos de 500 ms.

## Out of scope
A ferramenta não lista tarefas.
A ferramenta não cria uma tarefa.
A ferramenta não inativa uma tarefa.
A ferramenta não apaga um item da agenda.
O aplicativo móvel fica fora do escopo.

## Assumptions
- O nome da ferramenta é excluir_tarefa.
- A exclusão é um DELETE no PostgreSQL.
- A tabela se chama tarefa.
- O PostgreSQL apaga o vínculo em tarefa_agenda quando a tarefa some.
- A ferramenta entra no servidor MCP da porta 18080.
- Os testes leem a tabela na mesma transação e depois desfazem a transação.
- O teste de tempo abre a conexão antes de medir a chamada.
