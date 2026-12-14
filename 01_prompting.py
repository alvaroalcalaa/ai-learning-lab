"""01 · Prompting: system prompt, few-shot y salida estructurada.

Ejecuta:  python 01_prompting.py
"""
import json

from common import ask

# 1) Prompt "a pelo" ---------------------------------------------------------
print("=== 1. Prompt simple ===")
print(ask("Explica qué es un tablero Kanban en una frase."))

# 2) System prompt: le damos un rol y un estilo -------------------------------
print("\n=== 2. Con system prompt ===")
system = "Eres un coach ágil que explica todo con ejemplos de una fábrica de almendras. Máximo 3 frases."
print(ask("¿Qué es un cuello de botella?", system=system))

# 3) Few-shot + salida JSON: clasificar textos de forma fiable ----------------
print("\n=== 3. Few-shot con salida JSON ===")
system = (
    "Clasificas peticiones de clientes. Responde SOLO con JSON válido con las claves "
    '"categoria" (una de: incidencia, mejora, consulta) y "urgencia" (alta, media, baja).'
)
ejemplos = """Ejemplos:
Texto: "La línea 3 está parada y no podemos envasar" -> {"categoria": "incidencia", "urgencia": "alta"}
Texto: "¿Podéis mandarme la ficha técnica?" -> {"categoria": "consulta", "urgencia": "baja"}
"""
peticion = "Estaría bien que el informe semanal incluyera las mermas por turno."
raw = ask(f'{ejemplos}\nTexto: "{peticion}" ->', system=system, temperature=0)
datos = json.loads(raw)  # si falla, el prompt necesita mejorar 😉
print(datos)

# RETO --------------------------------------------------------------------------
# 1. Ejecuta el bloque 1 con temperature=0 y con temperature=1 varias veces. ¿Qué cambia?
# 2. Añade una clave "resumen" al JSON del bloque 3.
# 3. Pásale 5 peticiones reales de tu trabajo y comprueba cuántas clasifica bien.
