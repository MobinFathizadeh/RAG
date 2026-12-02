
import os

from dotenv import load_dotenv

load_dotenv()

from rag.providers.ollama_provider import generate as ollama_generate
from rag.providers.crowllm_provider import generate as crowllm_generate


LLM_PROVIDER = os.getenv(
    "LLM_PROVIDER",
    "ollama"
)


def build_prompt(question, context):

    prompt = f"""
You are a reliable university educational assistant.

Answer the user's question using only the provided context.

Rules:
1. Always answer in Persian.
2. Use only information available in the provided context.
3. Preserve technical terms and their correct meanings.
4. Never invent or guess the expansion or translation of abbreviations.
5. If an abbreviation is explained in the context, use that explanation.
6. If the context does not explain an abbreviation, keep the original abbreviation.
7. Do not invent facts or add unsupported explanations.
8. If the context does not contain enough information,
   clearly state that the available documents are insufficient.
9. Keep the answer clear, accurate, and concise.
10. Do not include source page numbers in the answer.

Context:
{context}

Question:
{question}

Answer:
"""

    return prompt


def generate_answer(question, context):

    prompt = build_prompt(
        question,
        context
    )

    if LLM_PROVIDER == "ollama":

        return ollama_generate(prompt)

    elif LLM_PROVIDER == "crowllm":

        return crowllm_generate(prompt)

    raise ValueError(
        f"Unsupported LLM provider: {LLM_PROVIDER}"
    )
