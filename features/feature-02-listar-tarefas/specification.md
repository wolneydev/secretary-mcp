# Specification: Listar tarefas

## What
A ferramenta listar_tarefas devolve as tarefas do PostgreSQL.
Cada item traz o id, o título e o campo feita.

## Why
Claude e Codex leem as tarefas no mesmo PostgreSQL da criação.
A pessoa vê a tarefa no mesmo lugar da agenda.

## Users
Claude usa a ferramenta listar_tarefas.
Codex usa a ferramenta listar_tarefas.

## Acceptance criteria
- [x] A ferramenta devolve cada tarefa quando a tabela tem até 100 tarefas.
- [x] A ferramenta devolve 100 tarefas quando a tabela tem mais de 100 tarefas.
- [x] A primeira tarefa da lista é a mais nova.
- [x] A ferramenta devolve uma lista vazia quando o PostgreSQL não tem tarefa.
- [x] Cada item traz o id, o título e o campo feita.
- [x] A chamada termina em menos de 500 ms.

## Out of scope
A ferramenta não cria uma tarefa.
A ferramenta não filtra pelo campo feita.
A ferramenta não devolve mais de 100 tarefas.
A ferramenta não lê a agenda.
O aplicativo móvel fica fora do escopo.

## Assumptions
- O nome da ferramenta é listar_tarefas.
- A lista vem da tarefa mais nova para a mais antiga.
- A lista traz no máximo 100 tarefas.
- A ordem usa a coluna criada_em.
- A ferramenta entra no servidor MCP da porta 18080.
- Os testes desfazem a transação no fim.
- O teste de tempo abre a conexão antes de medir a chamada.
