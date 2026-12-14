# 🗺️ Roadmap: IA moderna aplicada (8 semanas)

Ritmo orientativo: 3–4 h por semana. Cada bloque tiene **objetivo**, **práctica** y **entregable**.

## Semana 1 · Fundamentos de LLMs
- **Objetivo:** entender tokens, ventana de contexto, temperatura y por qué los modelos "alucinan".
- **Práctica:** `01_prompting.py`. Cambia la temperatura y compara respuestas.
- **Entregable:** una tabla con 3 prompts y cómo cambia la salida.

## Semana 2 · Prompting serio
- **Objetivo:** system prompts, few-shot, salida estructurada (JSON) y cadenas de prompts.
- **Práctica:** convierte un proceso real (p. ej. clasificar oportunidades del CRM) en un prompt con salida JSON.
- **Entregable:** prompt versionado + 10 ejemplos de entrada/salida.

## Semana 3 · RAG (Retrieval-Augmented Generation)
- **Objetivo:** responder con información propia sin reentrenar el modelo.
- **Práctica:** `02_rag_minimo.py`. Después sustituye la búsqueda TF-IDF por embeddings.
- **Entregable:** un "pregúntale a tus manuales" con 5 documentos tuyos (p. ej. manuales de Jira).

## Semana 4 · Agentes y tool use
- **Objetivo:** que el modelo use herramientas (APIs, cálculos, búsquedas) en un bucle.
- **Práctica:** `03_agente_tools.py`. Añade una herramienta nueva.
- **Entregable:** agente que consulte una API real (Jira, calendario, clima…).

## Semana 5 · MCP (Model Context Protocol)
- **Objetivo:** exponer herramientas propias de forma estándar para cualquier cliente compatible.
- **Práctica:** `04_mcp_server.py`. Conéctalo a Claude Desktop o Claude Code.
- **Entregable:** un servidor MCP con 2–3 herramientas útiles para tu trabajo.

## Semana 6 · Evaluación (evals)
- **Objetivo:** medir calidad en vez de "parece que funciona".
- **Práctica:** `05_evals.py`. Crea 20 casos de prueba para tu prompt de la semana 2.
- **Entregable:** informe con % de aciertos antes/después de mejorar el prompt.

## Semana 7 · Producción
- **Objetivo:** coste, latencia, caché de prompts, reintentos, logs y seguridad (prompt injection, datos sensibles).
- **Práctica:** añade logs y control de errores a uno de tus scripts.
- **Entregable:** checklist de puesta en producción aplicada a un caso real.

## Semana 8 · Proyecto final
- **Objetivo:** unirlo todo.
- **Idea:** asistente interno con RAG sobre documentación + herramientas vía MCP + evals.
- **Entregable:** demo grabada de 3 minutos y README del proyecto.

---

## 📖 Lecturas recomendadas
- Documentación de Anthropic: https://docs.claude.com
- Guía de prompt engineering: https://docs.claude.com/en/docs/build-with-claude/prompt-engineering/overview
- Especificación de MCP: https://modelcontextprotocol.io
- "Building effective agents" (Anthropic): https://www.anthropic.com/research/building-effective-agents
