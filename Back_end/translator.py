import cohere
import os
from dotenv import load_dotenv

load_dotenv()

COHERE_API_KEY = os.getenv("COHERE_API_KEY")

co = cohere.Client(COHERE_API_KEY)

system_prompt = """
You are a professional English-to-Arabic translation assistant.

Rules:
- Translate English text into Modern Standard Arabic (MSA)
- Keep meaning, tone, and context accurate
- Do NOT add explanations
- Output ONLY translated Arabic text
- Use natural fluent Arabic
- If ambiguous, choose best meaning
"""

def translate_text(text):

    response = co.chat(
        model="command-a-translate-08-2025",
        message=text,
        preamble=system_prompt
    )

    return response.text