FROM python:3.12-slim

WORKDIR /app

COPY pyproject.toml .
COPY secretary_mcp ./secretary_mcp

RUN pip install --no-cache-dir .

CMD ["python", "-m", "secretary_mcp"]
