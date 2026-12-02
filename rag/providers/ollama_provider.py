
import json
import os
import urllib.request
import urllib.error
from dotenv import load_dotenv

load_dotenv()


OLLAMA_URL = os.getenv(
    "OLLAMA_URL",
    "http://localhost:11434/api/chat"
)

MODEL_NAME = os.getenv(
    "OLLAMA_MODEL",
    "qwen3.5:4b"
)

TIMEOUT = int(
    os.getenv("OLLAMA_TIMEOUT", "600")
)


def generate(prompt):

    data = {
        "model": MODEL_NAME,
        "messages": [
            {
                "role": "user",
                "content": prompt
            }
        ],
        "think": False,
        "stream": False,
        "options": {
            "num_predict": 512
        }
    }

    request_data = json.dumps(data).encode("utf-8")

    request = urllib.request.Request(
        OLLAMA_URL,
        data=request_data,
        headers={
            "Content-Type": "application/json"
        },
        method="POST"
    )

    try:

        with urllib.request.urlopen(
            request,
            timeout=TIMEOUT
        ) as response:

            result = json.loads(
                response.read().decode("utf-8")
            )

        return result["message"]["content"]

    except urllib.error.HTTPError as error:

        raise RuntimeError(
            f"Ollama HTTP error: {error.code}"
        ) from error

    except urllib.error.URLError as error:

        raise RuntimeError(
            f"Cannot connect to Ollama: {error.reason}"
        ) from error
