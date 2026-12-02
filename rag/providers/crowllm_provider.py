
import os
import requests

from dotenv import load_dotenv

load_dotenv()


CROWLLM_URL = "https://crowllm.com/v1/chat/completions"

API_KEY = os.getenv("CROWLLM_API_KEY")

MODEL_NAME = os.getenv(
    "CROWLLM_MODEL",
    "qwen3.6-35b-a3b:free"
)

TIMEOUT = int(
    os.getenv("CROWLLM_TIMEOUT", "180")
)


def generate(prompt):

    if not API_KEY:
        raise RuntimeError(
            "CROWLLM_API_KEY is not configured."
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
        "stream": False
    }

    try:

        response = requests.post(
            CROWLLM_URL,
            headers=headers,
            json=data,
            timeout=TIMEOUT
        )

        response.raise_for_status()

        result = response.json()

        return result["choices"][0]["message"]["content"]

    except requests.exceptions.RequestException as error:

        raise RuntimeError(
            f"CrowLLM API request failed: {error}"
        ) from error

    except (KeyError, IndexError, TypeError) as error:

        raise RuntimeError(
            "Invalid response received from CrowLLM."
        ) from error
