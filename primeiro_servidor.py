"""Primeiro servidor MCP do curso.

Expõe uma única ferramenta (tool), `pedidos_realizados`, que um cliente MCP
(ex.: Claude) pode chamar para saber o volume de pedidos do marketplace.

Execução:
    python primeiro_servidor.py
O servidor fica disponível em http://127.0.0.1:8002/mcp
"""

from typing import Literal

from fastmcp import FastMCP

# Instância do servidor; o nome é o identificador que o cliente enxerga.
servidor = FastMCP("primeiro-servidor")

# Valores fixos, só de exemplo: o servidor de verdade consulta o banco.
PEDIDOS_POR_PERIODO = {"30d": 1400, "90d": 4200, "12m": 16795}


@servidor.tool
def pedidos_realizados(periodo: Literal["30d", "90d", "12m"] = "12m") -> dict:
    """Quantos pedidos o marketplace recebeu no período.

    Use para perguntas sobre volume de vendas.

    Args:
        periodo: janela de tempo — "30d" (30 dias), "90d" (90 dias)
            ou "12m" (12 meses, padrão).
    """
    # O Literal faz o FastMCP gerar um JSON Schema com enum, então o cliente
    # só consegue enviar valores válidos e o acesso ao dict não levanta KeyError.
    # A docstring acima vira a descrição da tool para o modelo: escreva-a
    # pensando em quando o LLM deve (ou não) usá-la.
    return {"periodo": periodo, "pedidos": PEDIDOS_POR_PERIODO[periodo]}


if __name__ == "__main__":
    # Transporte HTTP, sem sessão (stateless): cada requisição se basta,
    # o que facilita escalar horizontalmente atrás de um load balancer.
    # Bind em 127.0.0.1 expõe o servidor apenas localmente.
    servidor.run(transport="http", host="127.0.0.1", port=8002, stateless_http=True)
