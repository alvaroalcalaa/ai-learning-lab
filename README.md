# 🧪 AI Learning Lab

Laboratorio personal para aprender **IA moderna aplicada** con ejemplos pequeños, ejecutables y fáciles de leer.
Cada script es independiente: léelo, ejecútalo, rómpelo y vuelve a montarlo.

> Autor: Álvaro Alcalá · Hecho para aprender haciendo.

## 📚 Contenido

| # | Tema | Archivo | Qué aprendes |
|---|------|---------|--------------|
| 01 | Prompting | `01_prompting.py` | System prompt, few-shot, salida estructurada en JSON |
| 02 | RAG mínimo | `02_rag_minimo.py` | Trocear documentos, buscar fragmentos relevantes y responder citando |
| 03 | Agente con herramientas | `03_agente_tools.py` | Tool use: el modelo decide qué función llamar y con qué argumentos |
| 04 | Servidor MCP | `04_mcp_server.py` | Exponer tus propias herramientas a Claude u otros clientes vía MCP |
| 05 | Evals | `05_evals.py` | Medir si tu prompt/agente funciona con un set de casos de prueba |

El plan de estudio completo, con lecturas y ejercicios, está en [`ROADMAP.md`](ROADMAP.md).

## 🚀 Puesta en marcha

```bash
git clone https://github.com/alvaroalcalaa/ai-learning-lab.git
cd ai-learning-lab
python -m venv .venv && source .venv/bin/activate   # en Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp env.example .env   # y pon tu clave en ANTHROPIC_API_KEY
python 01_prompting.py
```

Necesitas una API key de Anthropic (https://console.anthropic.com). Todos los ejemplos usan el modelo
definido en la variable `MODEL` (por defecto `claude-sonnet-5-5`), así que puedes cambiarlo sin tocar código.

## 🧭 Cómo usar este repo

1. Lee el script de arriba abajo: están comentados para entenderse solos.
2. Ejecútalo tal cual.
3. Haz el **reto** que hay al final de cada archivo.
4. Apunta lo aprendido en `NOTAS.md` (créalo tú) — escribir es la mejor forma de fijarlo.

## 📄 Licencia

MIT — úsalo, cópialo y mejóralo.
