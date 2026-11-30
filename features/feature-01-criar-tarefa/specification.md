# Specification: Criar uma tarefa

## What
A ferramenta criar_tarefa cria uma tarefa no PostgreSQL.
A resposta traz o id, o título e o campo feita.

## Why
Claude e Codex gravam a tarefa no mesmo PostgreSQL da agenda.
A pessoa guarda a tarefa nesse lugar, junto da agenda.

## Users
Claude usa a ferramenta criar_tarefa.
Codex usa a ferramenta criar_tarefa.

## Acceptance criteria
- [x] Uma chamada com um título de 1 a 200 caracteres cria uma linha e devolve o id.
- [x] Uma chamada com um título vazio devolve um erro e não cria linha.
- [x] Uma chamada com mais de 200 caracteres devolve um erro e não cria linha.
- [x] A tarefa nova fica com feita igual a falso.
- [x] A chamada termina em menos de 500 ms.

## Out of scope
A ferramenta não lista tarefas.
A ferramenta não cria um item da agenda.
A ferramenta não liga a tarefa a um item da agenda.
A ferramenta não altera uma tarefa existente.
O aplicativo móvel fica fora do escopo.

## Assumptions
- O nome da ferramenta é criar_tarefa.
- O título tem de 1 a 200 caracteres.
- A tarefa nova tem feita igual a falso.
- O PostgreSQL guarda as tarefas de uma pessoa.
- A tabela se chama tarefa.
- A coluna id é um inteiro gerado pelo PostgreSQL.
- O servidor usa asyncpg.
- O pacote Python do SDK se chama mcp.
- O servidor MCP escuta em 0.0.0.0 na porta 18080.
- Os testes leem a linha na mesma transação e depois desfazem a transação.
- O teste de tempo abre a conexão antes de medir a chamada.
