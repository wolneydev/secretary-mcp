# Specification: Criar um item da agenda

## What
A ferramenta criar_item_agenda cria um item da agenda no PostgreSQL.
A resposta traz o id, o título, o início e o fim.

## Why
Claude e Codex gravam o item no mesmo PostgreSQL das tarefas.
A agenda deixa de ficar em outro lugar.

## Users
Claude usa a ferramenta criar_item_agenda.
Codex usa a ferramenta criar_item_agenda.

## Acceptance criteria
- [x] Um título de 1 a 200 caracteres e um fim posterior ao início criam uma linha e devolvem o id.
- [x] Um fim anterior ao início devolve um erro e não cria linha.
- [x] Um título vazio devolve um erro e não cria linha.
- [x] Um título com mais de 200 caracteres devolve um erro e não cria linha.
- [x] Uma data sem fuso devolve um erro e não cria linha.
- [x] A chamada termina em menos de 500 ms.

## Out of scope
A ferramenta não lista a agenda.
A ferramenta não cria uma tarefa.
A ferramenta não liga uma tarefa ao item.
A ferramenta não altera um item existente.
O aplicativo móvel fica fora do escopo.

## Assumptions
- O nome da ferramenta é criar_item_agenda.
- A tabela se chama item_agenda.
- O início e o fim usam data e hora com fuso, no formato ISO-8601.
- O fim tem de ser posterior ao início.
- O título tem de 1 a 200 caracteres.
- O PostgreSQL guarda a agenda de uma pessoa.
- O pacote secretary_mcp é criado se ele não existe.
- O servidor MCP escuta em 0.0.0.0 na porta 18080.
- O servidor usa asyncpg.
- O pacote Python do SDK se chama mcp.
- Os testes leem a linha na mesma transação e depois desfazem a transação.
- O teste de tempo abre a conexão antes de medir a chamada.
