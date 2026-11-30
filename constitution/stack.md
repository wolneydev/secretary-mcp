# Stack

## Front end
O painel HTML roda na porta 18081.
O painel fica no mesmo processo Python do servidor.

## Back end
O servidor usa Python.
O servidor usa o SDK MCP oficial.

## Database
O banco de dados é PostgreSQL.
Um servidor guarda as tarefas e a agenda.

## Test tools
Os testes usam pytest.
Os testes usam pytest-asyncio.
Os testes cobrem as ferramentas MCP.

## Hosting
Um contêiner Docker roda na máquina local.

## Reason for each choice
O painel HTML existe, porque o administrador gera os hashes no navegador.
O painel usa a porta 18081, porque o MCP permanece na porta 18080.
O servidor usa Python, porque o SDK MCP oficial existe para Python.
O banco é PostgreSQL, porque as tarefas e a agenda ficam em um só lugar.
Os testes usam pytest e pytest-asyncio, porque as chamadas MCP são assíncronas.
O contêiner Docker roda na máquina local, porque o mesmo ambiente sobe sem nuvem.
