# Curso MCP — Primeiro Servidor

Servidor MCP de exemplo, feito com [FastMCP](https://gofastmcp.com), que expõe a tool `pedidos_realizados`. Ela retorna a quantidade de pedidos de um marketplace em um período.

> Os valores são fixos, apenas para fins didáticos. Um servidor real consultaria o banco de dados.

## Requisitos

- Python 3.10 ou superior (testado com 3.11)
- pip

## Instalação

```powershell
# (opcional, recomendado) criar e ativar um ambiente virtual
python -m venv .venv
.venv\Scripts\Activate.ps1

# instalar a dependência
pip install fastmcp
```

No Linux/macOS, ative o ambiente com `source .venv/bin/activate`.

## Como rodar

```powershell
python primeiro_servidor.py
```

O servidor sobe em modo HTTP *stateless* em:

```
http://127.0.0.1:8002/mcp
```

Ele escuta apenas em `127.0.0.1`, ou seja, só aceita conexões da própria máquina.

## Como testar

### Com o MCP Inspector

Com o servidor rodando, em outro terminal:

```powershell
npx @modelcontextprotocol/inspector
```

Na interface, escolha o transporte **Streamable HTTP**, informe a URL `http://127.0.0.1:8002/mcp` e conecte. Depois use **Tools → List Tools** e execute `pedidos_realizados`.

### Com um cliente Python (FastMCP)

```python
import asyncio
from fastmcp import Client

async def main():
    async with Client("http://127.0.0.1:8002/mcp") as client:
        resultado = await client.call_tool("pedidos_realizados", {"periodo": "30d"})
        print(resultado.data)

asyncio.run(main())
```

Saída esperada: `{'periodo': '30d', 'pedidos': 1400}`

### Com o Claude Code

```powershell
claude mcp add --transport http primeiro-servidor http://127.0.0.1:8002/mcp
```

## A tool disponível

| Tool | Parâmetro | Valores aceitos | Padrão |
|------|-----------|-----------------|--------|
| `pedidos_realizados` | `periodo` | `"30d"`, `"90d"`, `"12m"` | `"12m"` |

Exemplo de retorno:

```json
{"periodo": "12m", "pedidos": 16795}
```

## Configuração

Host, porta e modo *stateless* ficam na última linha de [primeiro_servidor.py](primeiro_servidor.py). Para mudar a porta, por exemplo, altere `port=8002`.

## Problemas comuns

- **Porta em uso:** mude o valor de `port` ou encerre o processo que usa a 8002.
- **`ModuleNotFoundError: fastmcp`:** o ambiente virtual não está ativo ou o `pip install fastmcp` não foi executado.
