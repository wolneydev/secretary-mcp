# Specification: Revogar um hash

## What
O painel revoga um hash filho pelo nome.
O hash revogado deixa de abrir o MCP.

## Why
O administrador corta o acesso de um dono sem apagar o nome.
O nome único permanece na tabela.

## Users
O administrador usa o painel.

## Acceptance criteria
- [x] Uma chamada sem o hash pai devolve um erro e não altera a linha.
- [x] O painel com o hash pai revoga o hash pelo nome.
- [x] O hash revogado não abre o MCP.
- [x] Um nome inexistente devolve um erro e não altera o PostgreSQL.
- [x] Uma segunda revogação devolve um erro e não altera a linha.
- [x] O painel não revoga o hash pai.
- [x] A chamada termina em menos de 500 ms.

## Out of scope
O painel não gera um hash.
O painel não lista hashes.
O painel não apaga a linha de chave_acesso.
O aplicativo móvel fica fora do escopo.

## Assumptions
- O painel escuta na porta 18081.
- O painel só aceita o valor de PARENT_HASH.
- O painel lê Authorization com o prefixo Bearer.
- A rota de revogação é POST /revogar.
- O corpo traz o campo nome.
- A resposta de sucesso é HTML 200.
- A resposta de erro é HTML 400.
- A mensagem sem hash pai é "O hash pai está ausente."
- A mensagem de nome vazio é "O nome está vazio."
- A mensagem de nome inexistente é "O nome não existe."
- A mensagem de hash já revogado é "O hash já está revogado."
- A revogação marca revogado igual a verdadeiro.
- A linha permanece depois da revogação.
- O hash pai não é uma linha da tabela.
- Um nome igual ao valor de PARENT_HASH não cria linha.
- Os testes desfazem a transação no fim.
- O teste de tempo abre a conexão antes de medir a chamada.
