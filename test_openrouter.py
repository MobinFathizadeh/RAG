
from rag.providers.openrouter_provider import generate


prompt = """
به زبان فارسی پاسخ بده.

TCP چیست و مخفف چه عبارتی است؟
"""


try:

    answer = generate(prompt)

    print("\nModel Answer:\n")
    print(answer)

except Exception as error:

    print("\nError:")
    print(error)
