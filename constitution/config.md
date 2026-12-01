# Config

## Dockerfile
- Base image: python:3.12-slim
- Build steps:
  O Dockerfile copia o projeto.
  O Dockerfile instala as dependências com pip.
  O Dockerfile não roda testes.
- Run command: python -m secretary_mcp
- Exposed ports: 80 (painel) e 8000 (MCP)

## docker-compose.yml
- Services:
  O servidor Python roda em um contêiner.
  O PostgreSQL roda em um contêiner.
  O PostgreSQL usa a imagem postgres:16.
  O projeto não constrói a imagem do PostgreSQL.
  O comando docker compose up -d inicia os serviços.
- Ports:
  O servidor Python usa a porta 8000 para o MCP.
  O painel usa a porta 80.
  Na máquina e no contêiner, o PostgreSQL usa a porta 5432.
  A imagem Python expõe 80 e 8000.
- Env file:
  O arquivo .env guarda PARENT_HASH.
  O arquivo .env não entra no git.
  O arquivo .env.example traz o nome PARENT_HASH sem segredo real.
- Volumes:
  Um volume nomeado guarda os dados do PostgreSQL.
  O servidor Python não usa volume.
- Networks:
  Os dois serviços usam uma rede bridge com o nome secretary.

## Environment variables
| Name | Purpose | Example |
|---|---|---|
| DATABASE_URL | Liga o servidor Python ao PostgreSQL. | postgresql://secretary:secretary@postgres:5432/secretary |
| PARENT_HASH | Autoriza o administrador no MCP e no painel. | troque-este-valor |
| POSTGRES_USER | Cria o usuário. | secretary |
| POSTGRES_PASSWORD | Cria a senha. | secretary |
| POSTGRES_DB | Cria o banco. | secretary |
