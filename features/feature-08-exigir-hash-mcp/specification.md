# Specification: Exigir hash para conectar ao MCP

## What
O MCP só executa uma ferramenta quando a chamada traz um hash válido.
O hash pai e um hash filho ativo abrem as ferramentas.

## Why
Claude e Codex só chamam o MCP com um hash.
Um segredo ausente ou inválido não altera o PostgreSQL.

## Users
Claude usa um hash para chamar o MCP.
Codex usa um hash para chamar o MCP.
O administrador usa o hash pai.

## Acceptance criteria
- [x] O servidor não sobe sem PARENT_HASH.
- [x] Uma chamada com o hash pai executa a ferramenta.
- [x] Uma chamada com um hash filho ativo executa a ferramenta.
- [x] Uma chamada sem segredo devolve um erro e não altera o PostgreSQL.
- [x] Uma chamada com segredo errado devolve um erro e não altera o PostgreSQL.
- [x] Uma chamada com hash revogado devolve um erro e não altera o PostgreSQL.
- [x] A chamada autorizada termina em menos de 500 ms.

## Out of scope
O painel fica fora desta feature.
A feature não gera um hash filho.
OAuth fica fora do escopo.
O aplicativo móvel fica fora do escopo.

## Assumptions
- A variável de ambiente se chama PARENT_HASH.
- O cliente envia Authorization com o prefixo Bearer.
- A tabela se chama chave_acesso.
- A tabela tem nome, sha256, revogado e criada_em.
- O nome tem de 1 a 80 caracteres e é único.
- revogado começa falso.
- O PostgreSQL guarda o SHA-256 do segredo filho.
- O hash pai não é uma linha da tabela.
- O hash revogado tem revogado igual a verdadeiro.
- A checagem ocorre na execução da ferramenta.
- O initialize do MCP não exige hash.
- O servidor MCP escuta na porta 18080.
- Os testes desfazem a transação no fim.
- O teste de tempo abre a conexão antes de medir a chamada.
