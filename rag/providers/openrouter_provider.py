
import os
import requests

from dotenv import load_dotenv

load_dotenv()


OPENROUTER_URL = "https://openrouter.ai/api/v1/chat/completions"

API_KEY = os.getenv("OPENROUTER_API_KEY")

MODEL_NAME = os.getenv(
    "OPENROUTER_MODEL",
    "nvidia/nemotron-3-ultra-550b-a55b:free"
)

TIMEOUT = int(
    os.getenv("OPENROUTER_TIMEOUT", "180")
)


def generate(prompt):

    if not API_KEY:
        raise RuntimeError(
            "OPENROUTER_API_KEY is not configured."
        )

    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }

    data = {
        "model": MODEL_NAME,
        "messages": [
            {
                "role": "user",
                "content": prompt
            }
        ],
        "reasoning": {
            "enabled": True
        }
    }

    try:

        response = requests.post(
            OPENROUTER_URL,
            headers=headers,
            json=data,
            timeout=TIMEOUT
        )

        response.raise_for_status()

        result = response.json()

        return result["choices"][0]["message"]["content"]

    except requests.exceptions.RequestException as error:

        raise RuntimeError(
            f"OpenRouter API request failed: {error}"
        ) from error

    except (KeyError, IndexError, TypeError) as error:

        raise RuntimeError(
            "Invalid response received from OpenRouter."
        ) from error
