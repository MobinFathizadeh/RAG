
from rag.pipeline import answer_question


question = "شیءگرایی چیست؟"

result = answer_question(
    question=question
)


print("\nQuestion:")
print(question)

print("\nAnswer:")
print(result["answer"])

print("\nSources:")

for source in result["sources"]:

    print("\nDocument ID:", source["document_id"])
    print("File name:", source["file_name"])
    print("Page:", source["page"])
