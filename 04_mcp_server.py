"""04 · Servidor MCP propio (Model Context Protocol).

MCP es un estándar para exponer herramientas y datos a clientes de IA (Claude Desktop,
Claude Code, IDEs…). Escribes las herramientas una vez y cualquier cliente MCP las usa.

Probar en local:   mcp dev 04_mcp_server.py
Usar en Claude Desktop: añade en su configuración (claude_desktop_config.json):

    {
      "mcpServers": {
        "learning-lab": {"command": "python", "args": ["RUTA/A/04_mcp_server.py"]}
      }
    }
"""
from datetime import date

from mcp.server.fastmcp import FastMCP

mcp = FastMCP("learning-lab")

GLOSARIO = {
    "rag": "Retrieval-Augmented Generation: recuperar documentos relevantes y pasárselos al modelo.",
    "mcp": "Model Context Protocol: estándar para conectar herramientas y datos a modelos de IA.",
    "eval": "Conjunto de casos de prueba para medir la calidad de un prompt o agente.",
    "tool use": "Capacidad del modelo para pedir que se ejecute una función con ciertos argumentos.",
}


@mcp.tool()
def definir(termino: str) -> str:
    """Devuelve la definición de un término de IA del glosario del laboratorio."""
    return GLOSARIO.get(termino.lower(), f"'{termino}' no está en el glosario. ¡Añádelo!")


@mcp.tool()
def semana_del_roadmap(fecha_inicio: str) -> str:
    """Dice en qué semana del roadmap de 8 semanas estás, dada la fecha de inicio (AAAA-MM-DD)."""
    dias = (date.today() - date.fromisoformat(fecha_inicio)).days
    semana = max(1, min(8, dias // 7 + 1))
    return f"Estás en la semana {semana} de 8."


@mcp.resource("glosario://terminos")
def listar_terminos() -> str:
    """Lista de términos disponibles en el glosario."""
    return "\n".join(sorted(GLOSARIO))


if __name__ == "__main__":
    mcp.run()

# RETO --------------------------------------------------------------------------
# 1. Añade una herramienta que lea tus NOTAS.md y devuelva lo aprendido una semana concreta.
# 2. Conecta el servidor a Claude Desktop y pídele: "define RAG usando learning-lab".
# 3. Expón una herramienta que consulte tu Jira (solo lectura) y pruébala desde Claude.
