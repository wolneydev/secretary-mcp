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
  O Caddy escuta 80 e 443 na VPS.
  O MCP escuta 8000 só na rede Docker.
  O painel escuta 80 só na rede Docker.
  Na máquina e no contêiner, o PostgreSQL usa a porta 5432.
  A imagem Python expõe 80 e 8000.
- Env file:
  O arquivo .env guarda PARENT_HASH e DOMAIN.
  O arquivo .env não entra no git.
  O arquivo .env.example traz PARENT_HASH e DOMAIN sem segredo real.
- Volumes:
  Um volume nomeado guarda os dados do PostgreSQL.
  Um volume nomeado guarda os certificados do Caddy.
  O servidor Python não usa volume.
- Networks:
  Os dois serviços usam uma rede bridge com o nome secretary.

## Environment variables
| Name | Purpose | Example |
|---|---|---|
| DATABASE_URL | Liga o servidor Python ao PostgreSQL. | postgresql://secretary:secretary@postgres:5432/secretary |
| PARENT_HASH | Autoriza o administrador no MCP e no painel. | troque-este-valor |
| DOMAIN | Nome DNS para o Caddy pedir o certificado. | mcp.seudominio.com |
| POSTGRES_USER | Cria o usuário. | secretary |
| POSTGRES_PASSWORD | Cria a senha. | secretary |
| POSTGRES_DB | Cria o banco. | secretary |
