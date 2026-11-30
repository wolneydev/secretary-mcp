# Specification: Entrar no painel com o hash admin

## What
O administrador abre a URL /admin.
O administrador informa o hash pai em um campo.
A página autenticada mostra a lista e o formulário de criação.

## Why
O navegador não envia o cabeçalho Authorization.
A lista e a criação ficam numa URL isolada.
A entrada por e-mail fica para outra feature.

## Users
O administrador usa a URL /admin.

## Acceptance criteria
- [x] GET /admin sem cookie mostra o campo hash e não mostra a lista.
- [x] Um campo vazio devolve um erro, não grava cookie e não mostra a lista.
- [x] Um hash diferente de PARENT_HASH devolve um erro, não grava cookie e não mostra a lista.
- [x] Um hash igual a PARENT_HASH grava o cookie e redireciona para /admin.
- [x] GET /admin com cookie válido mostra o formulário de nome e a lista.
- [x] Essa lista não traz o segredo nem o SHA-256.
- [x] POST /admin/gerar sem cookie devolve um erro e não grava linha.
- [x] POST /admin/gerar com cookie válido grava o hash filho.
- [x] GET / não mostra o campo nome nem o campo hash.
- [x] A chamada termina em menos de 500 ms.

## Out of scope
A autenticação por e-mail fica fora desta feature.
A regra de um hash por usuário fica fora desta feature.
O painel não revoga um hash.
O MCP não aceita o cookie.
As rotas /hashes e /gerar continuam aceitando Authorization Bearer.
O aplicativo móvel fica fora do escopo.

## Assumptions
- A URL isolada é /admin na porta 18081.
- O campo do formulário se chama hash.
- O campo usa type password.
- A mensagem de campo vazio ou hash errado é "O hash pai está ausente."
- A resposta de erro do POST /admin é HTML 400.
- O POST certo responde 303 com Location /admin.
- O cookie se chama painel_admin.
- O cookie é HttpOnly, SameSite Strict e Path /admin.
- O cookie não tem Max-Age.
- O valor do cookie é o HMAC-SHA256 de "painel", com chave PARENT_HASH, em hexadecimal.
- Um cookie ausente ou inválido em GET /admin mostra só o campo hash.
- A lista reutiliza a leitura de no máximo 100 linhas.
- GET / responde 404.
- Os testes desfazem a transação no fim.
- O teste de tempo abre a conexão antes de medir a chamada.
