"""02 · RAG mínimo: responder con TUS documentos.

Pasos: trocear -> buscar los fragmentos más parecidos a la pregunta -> pasárselos al modelo.
Para que funcione sin servicios externos, la búsqueda usa TF-IDF (scikit-learn).

Ejecuta:  python 02_rag_minimo.py
"""
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from common import ask

# 1) "Base de conocimiento" de ejemplo (sustitúyela por tus documentos) -------
DOCUMENTOS = {
    "flujo_e2e.md": (
        "Los Proyectos E2E pasan por Backlog, Análisis preliminar, Definir Acciones, "
        "Ejecución, Validación y Finalizado. Desde cualquier estado activo se puede "
        "poner en Stand-By y reanudar más tarde."
    ),
    "bloqueos.md": (
        "Un bloqueo por falta de respuesta de proveedores lo resuelve Compras. "
        "Si la inversión no se aprueba, el responsable de desbloquear es Dirección."
    ),
    "tableros.md": (
        "Cada tablero tiene carriles por departamento. El backlog está en una pestaña "
        "separada para priorizar antes de empezar el análisis."
    ),
}


def trocear(texto: str, tam: int = 25) -> list[str]:
    palabras = texto.split()
    return [" ".join(palabras[i : i + tam]) for i in range(0, len(palabras), tam)]


fragmentos, fuentes = [], []
for nombre, texto in DOCUMENTOS.items():
    for f in trocear(texto):
        fragmentos.append(f)
        fuentes.append(nombre)

vectorizador = TfidfVectorizer()
matriz = vectorizador.fit_transform(fragmentos)


def buscar(pregunta: str, k: int = 2) -> list[tuple[str, str]]:
    sims = cosine_similarity(vectorizador.transform([pregunta]), matriz)[0]
    mejores = sims.argsort()[::-1][:k]
    return [(fuentes[i], fragmentos[i]) for i in mejores]


# 2) Pregunta + contexto recuperado --------------------------------------------
pregunta = "¿Quién desbloquea cuando un proveedor no responde?"
contexto = "\n".join(f"[{fuente}] {texto}" for fuente, texto in buscar(pregunta))

system = (
    "Responde SOLO con la información del contexto. Si no está, di que no lo sabes. "
    "Cita entre corchetes el documento del que sale cada dato."
)
print("Contexto recuperado:\n", contexto, "\n")
print("Respuesta:\n", ask(f"Contexto:\n{contexto}\n\nPregunta: {pregunta}", system=system, temperature=0))

# RETO --------------------------------------------------------------------------
# 1. Haz una pregunta cuya respuesta NO esté en los documentos. ¿Se inventa algo?
# 2. Carga tus propios .md/.txt desde una carpeta en lugar del diccionario DOCUMENTOS.
# 3. Cambia TF-IDF por embeddings (p. ej. sentence-transformers) y compara resultados.
