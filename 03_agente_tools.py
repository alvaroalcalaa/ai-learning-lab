"""03 · Agente con herramientas (tool use).

El modelo no ejecuta nada: te pide que llames a una función con ciertos argumentos.
Tú la ejecutas, le devuelves el resultado y repites hasta que responde al usuario.

Ejecuta:  python 03_agente_tools.py
"""
import json
from datetime import date

from common import MODEL, client

# 1) Herramientas: funciones Python normales ----------------------------------
PROYECTOS = {
    "E2E-1": {"estado": "Ejecución", "departamento": "Retail", "vence": "2027-01-31"},
    "E2E-2": {"estado": "Backlog", "departamento": "Industria", "vence": "2027-03-15"},
}


def consultar_proyecto(clave: str) -> dict:
    return PROYECTOS.get(clave, {"error": f"No existe {clave}"})


def dias_hasta(fecha: str) -> int:
    return (date.fromisoformat(fecha) - date.today()).days


FUNCIONES = {"consultar_proyecto": consultar_proyecto, "dias_hasta": dias_hasta}

# 2) Descripción de las herramientas para el modelo ---------------------------
TOOLS = [
    {
        "name": "consultar_proyecto",
        "description": "Devuelve estado, departamento y fecha de vencimiento de un proyecto por su clave (p. ej. E2E-1).",
        "input_schema": {"type": "object", "properties": {"clave": {"type": "string"}}, "required": ["clave"]},
    },
    {
        "name": "dias_hasta",
        "description": "Calcula cuántos días faltan hasta una fecha ISO (AAAA-MM-DD).",
        "input_schema": {"type": "object", "properties": {"fecha": {"type": "string"}}, "required": ["fecha"]},
    },
]


# 3) Bucle del agente ----------------------------------------------------------
def agente(pregunta: str, max_pasos: int = 5) -> str:
    mensajes = [{"role": "user", "content": pregunta}]
    for _ in range(max_pasos):
        resp = client.messages.create(model=MODEL, max_tokens=1024, tools=TOOLS, messages=mensajes)
        mensajes.append({"role": "assistant", "content": resp.content})

        if resp.stop_reason != "tool_use":
            return "".join(b.text for b in resp.content if b.type == "text")

        resultados = []
        for bloque in resp.content:
            if bloque.type == "tool_use":
                salida = FUNCIONES[bloque.name](**bloque.input)
                print(f"  🔧 {bloque.name}({bloque.input}) -> {salida}")
                resultados.append({"type": "tool_result", "tool_use_id": bloque.id, "content": json.dumps(salida)})
        mensajes.append({"role": "user", "content": resultados})
    return "He llegado al máximo de pasos."


print(agente("¿En qué estado está E2E-1 y cuántos días le quedan para vencer?"))

# RETO --------------------------------------------------------------------------
# 1. Añade una herramienta "mover_proyecto(clave, nuevo_estado)".
# 2. Haz que consultar_proyecto llame a la API real de Jira (requests + token).
# 3. ¿Qué pasa si preguntas por E2E-9? ¿Cómo gestiona el error el modelo?
