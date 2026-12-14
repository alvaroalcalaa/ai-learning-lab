"""05 · Evals: medir si tu prompt funciona de verdad.

Idea: un conjunto de casos (entrada + resultado esperado), ejecutar el prompt sobre todos
y calcular el % de aciertos. Cambias el prompt -> vuelves a medir -> comparas.

Ejecuta:  python 05_evals.py
"""
import json

from common import ask

SYSTEM = (
    "Clasificas peticiones de clientes. Responde SOLO con JSON válido con la clave "
    '"categoria" (una de: incidencia, mejora, consulta).'
)

CASOS = [
    ("La envasadora 2 no arranca desde esta mañana", "incidencia"),
    ("¿Me reenviáis el certificado de calidad del lote 45?", "consulta"),
    ("Sería útil añadir el turno al informe de mermas", "mejora"),
    ("Hay piezas defectuosas saliendo de la línea 1", "incidencia"),
    ("¿Cuál es el plazo de entrega para pistacho pelado?", "consulta"),
    ("Proponemos automatizar el alta de proveedores", "mejora"),
]


def clasificar(texto: str) -> str:
    raw = ask(f'Texto: "{texto}"', system=SYSTEM, temperature=0, max_tokens=100)
    try:
        return json.loads(raw)["categoria"]
    except (json.JSONDecodeError, KeyError):
        return "ERROR_FORMATO"


aciertos = 0
for texto, esperado in CASOS:
    obtenido = clasificar(texto)
    ok = obtenido == esperado
    aciertos += ok
    print(f"{'✅' if ok else '❌'} {texto[:50]:<50} esperado={esperado:<10} obtenido={obtenido}")

print(f"\nPrecisión: {aciertos}/{len(CASOS)} = {aciertos / len(CASOS):.0%}")

# RETO --------------------------------------------------------------------------
# 1. Añade 15 casos más, incluyendo casos ambiguos y "trampas".
# 2. Quita el few-shot / cambia el system prompt y mide si sube o baja la precisión.
# 3. Guarda los resultados en un CSV para comparar versiones del prompt a lo largo del tiempo.
