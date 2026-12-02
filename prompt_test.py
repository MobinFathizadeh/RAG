context = """
Object Orientation is a slightly different way of thinking
from the structured approach.

We combine related data and behaviour into classes.

Our program then creates instances of the class,
in the form of an object.
"""

question = "شیءگرایی چیست؟"


prompt = f"""
You are a university educational assistant.

Answer the user's question using only the provided context.

Rules:
1. Answer in Persian.
2. Do not use information outside the context.
3. If the answer is not available in the context,
   clearly say that the document does not contain
   enough information to answer.
4. Do not invent facts.

Context:
{context}

Question:
{question}

Answer:
"""


print(prompt)