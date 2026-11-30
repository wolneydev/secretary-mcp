# slatebend-sdd-flowchart

```mermaid
flowchart TD
    startNode["Inicio: slatebend-sdd.md. Feito."] --> lang{"Idioma escolhido? Feito."}
    lang -->|"Sim"| phaseA["Fase A: constituicao. Feito."]
    phaseA --> files["4 arquivos da constituicao. Feito."]
    files --> phaseB["Fase B: escrever os 4 arquivos. Feito."]
    phaseB --> f1["1. Criar uma tarefa. Feito."]
    f1 --> f2["2. Listar tarefas. Feito."]
    f2 --> f3["3. Criar um item da agenda. Feito."]
    f3 --> f4["4. Listar a agenda. Feito."]
    f4 --> f5["5. Ligar uma tarefa a um horario da agenda. Feito."]
    f5 --> f6["6. Excluir uma tarefa. Feito."]
    f6 --> f7["7. Excluir um item da agenda. Feito."]
    f7 --> review{"Revisao do usuario. Feito."}
    f7 --> f8["8. Exigir hash para conectar ao MCP. Feito."]
    f8 --> f9["9. Gerar um hash com nome único. Feito."]
    f9 --> f10["10. Listar hashes. Feito."]
    f10 --> f11["11. Revogar um hash. Feito."]
    f11 --> f12["12. Entrar no painel com o hash admin. Feito."]
    f11 --> review811{"Revisão do usuário das features 8 a 11."}
    f12 --> review12{"Revisão do usuário da feature 12."}
    review -->|"Nao"| edits["Usuario edita os arquivos. Feito."]
    edits --> review
    review -->|"Sim"| execute["Usuario pede a execucao. Feito."]
    execute --> phaseC["Fase C: tarefas e testes. Feito."]
    phaseC --> tests{"Testes passam? Feito."}
    tests -->|"Nao"| phaseC
    tests -->|"Sim"| doneNode["Fim. Feito."]
```
