
from rag.generator import generate_answer


question = "شیءگرایی چیست؟"

context = """
Object Orientation is a slightly different way of thinking
from the structured approach.

We combine related data and behaviour into classes.

Our program then creates instances of the class,
in the form of an object.
"""


answer = generate_answer(question, context)


print("\nQuestion:")
print(question)

print("\nAnswer:")
print(answer)
