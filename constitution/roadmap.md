# Roadmap

## SDD flow
1. A fase A responde as perguntas.
2. A fase A aprova a constituição.
3. A fase B escreve os 4 arquivos de cada funcionalidade.
4. O usuário revisa os arquivos.
5. A fase C começa quando o usuário pede a execução.
6. O modelo executa as tarefas.
7. O modelo roda os testes.
8. O modelo preenche validation.md.

## Feature list
| Order | Feature | Depends on | Status |
|---|---|---|---|
| 1 | Criar uma tarefa. | Nenhuma | Done |
| 2 | Listar tarefas. | Criar uma tarefa. | Done |
| 3 | Criar um item da agenda. | Nenhuma | Done |
| 4 | Listar a agenda. | Criar um item da agenda. | Done |
| 5 | Ligar uma tarefa a um horário da agenda. | Criar uma tarefa. Criar um item da agenda. | Done |
| 6 | Excluir uma tarefa. | Criar uma tarefa. | Done |
| 7 | Excluir um item da agenda. | Criar um item da agenda. | Done |
| 8 | Exigir hash para conectar ao MCP. | Nenhuma | Done |
| 9 | Gerar um hash com nome único. | Exigir hash para conectar ao MCP. | Done |
| 10 | Listar hashes. | Gerar um hash com nome único. | Done |
| 11 | Revogar um hash. | Exigir hash para conectar ao MCP. Gerar um hash com nome único. | Done |
| 12 | Entrar no painel com o hash admin. | Gerar um hash com nome único. Listar hashes. | Done |
