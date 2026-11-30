# Specification: Listar hashes

## What
O painel lista os hashes filhos.
Cada item traz o nome, a data de criação e se está revogado.

## Why
O administrador vê os donos dos hashes no mesmo painel da geração.
A lista não devolve o segredo.

## Users
O administrador usa o painel.

## Acceptance criteria
- [x] Uma chamada sem o hash pai devolve um erro e não lê a lista.
- [x] Cada item traz o nome, a data de criação e se está revogado.
- [x] A lista não traz o segredo nem o SHA-256.
- [x] A primeira linha da lista é a mais nova.
- [x] O painel devolve uma lista vazia quando chave_acesso não tem linha.
- [x] A lista traz no máximo 100 linhas.
- [x] A chamada termina em menos de 500 ms.

## Out of scope
O painel não gera um hash.
O painel não revoga um hash.
A lista não devolve o hash pai.
O aplicativo móvel fica fora do escopo.

## Assumptions
- O painel escuta na porta 18081.
- O painel só aceita o valor de PARENT_HASH.
- O painel lê Authorization com o prefixo Bearer.
- A resposta de sucesso é HTML 200.
- A resposta de erro é HTML 400.
- A lista vem da linha mais nova para a mais antiga.
- A ordem usa a coluna criada_em.
- A lista traz no máximo 100 linhas.
- A tabela se chama chave_acesso.
- Os testes desfazem a transação no fim.
- O teste de tempo abre a conexão antes de medir a chamada.
