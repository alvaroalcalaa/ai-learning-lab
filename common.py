"""Utilidades compartidas por todos los ejemplos."""
import os

from anthropic import Anthropic
from dotenv import load_dotenv

load_dotenv()

MODEL = os.getenv("MODEL", "claude-sonnet-5-5")
client = Anthropic()  # lee ANTHROPIC_API_KEY del entorno


def ask(prompt: str, system: str = "", max_tokens: int = 1024, temperature: float = 0.7) -> str:
    """Envía un único mensaje y devuelve el texto de la respuesta."""
    response = client.messages.create(
        model=MODEL,
        max_tokens=max_tokens,
        temperature=temperature,
        system=system,
        messages=[{"role": "user", "content": prompt}],
    )
    return "".join(block.text for block in response.content if block.type == "text")
