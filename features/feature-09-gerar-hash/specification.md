# Specification: Gerar um hash com nome único

## What
O painel gera um hash filho com um nome único.
A resposta mostra o segredo uma vez.

## Why
O administrador cria o hash de Claude ou de Codex no painel.
O PostgreSQL guarda só o SHA-256.

## Users
O administrador usa o painel.

## Acceptance criteria
- [x] Uma chamada sem o hash pai devolve um erro e não grava linha.
- [x] Um nome de 1 a 80 caracteres grava o SHA-256 e mostra o segredo uma vez.
- [x] Um nome vazio devolve um erro e não grava linha.
- [x] Um nome com mais de 80 caracteres devolve um erro e não grava linha.
- [x] Um nome repetido devolve um erro e não grava linha.
- [x] A chamada termina em menos de 500 ms.

## Out of scope
O painel não lista hashes.
O painel não revoga um hash.
A ferramenta MCP não muda nesta feature.
O aplicativo móvel fica fora do escopo.

## Assumptions
- O painel escuta na porta 18081.
- O painel só aceita o valor de PARENT_HASH.
- O painel lê Authorization com o prefixo Bearer.
- A resposta de sucesso é HTML 200.
- A resposta de erro é HTML 400.
- O nome tem de 1 a 80 caracteres.
- O nome permanece único depois da revogação.
- A resposta de geração é a única tela com o segredo.
- A tabela se chama chave_acesso.
- Os testes desfazem a transação no fim.
- O teste de tempo abre a conexão antes de medir a chamada.
