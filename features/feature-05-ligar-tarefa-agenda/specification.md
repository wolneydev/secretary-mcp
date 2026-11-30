# Specification: Ligar uma tarefa a um horário da agenda

## What
A ferramenta ligar_tarefa_agenda grava o vínculo entre uma tarefa e um item da agenda.
A resposta traz o id da tarefa e o id do item.

## Why
A tarefa e o horário ficam no mesmo PostgreSQL.
Claude e Codex leem o horário da tarefa nesse lugar.

## Users
Claude usa a ferramenta ligar_tarefa_agenda.
Codex usa a ferramenta ligar_tarefa_agenda.

## Acceptance criteria
- [x] Uma tarefa existente e um item existente gravam o vínculo e devolvem os dois ids.
- [x] Um id inexistente devolve um erro e não grava vínculo.
- [x] Uma segunda chamada para a mesma tarefa troca o item anterior.
- [x] A chamada termina em menos de 500 ms.

## Out of scope
A ferramenta não cria a tarefa.
A ferramenta não cria o item da agenda.
A ferramenta não apaga o vínculo.
A ferramenta não liga uma tarefa a dois itens ao mesmo tempo.
O aplicativo móvel fica fora do escopo.

## Assumptions
- O nome da ferramenta é ligar_tarefa_agenda.
- A tabela se chama tarefa_agenda.
- A coluna tarefa_id é a chave da tabela.
- Uma tarefa fica ligada a um item da agenda.
- Uma chamada nova substitui o item anterior da mesma tarefa.
- Um item da agenda pode receber várias tarefas.
- A ferramenta entra no servidor MCP da porta 18080.
- Os testes desfazem a transação no fim.
- O teste de tempo abre a conexão antes de medir a chamada.
