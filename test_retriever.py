
from rag.retriever import retrieve


question = "What is object orientation?"


results = retrieve(question)


if not results:

    print("اطلاعات کافی در سند وجود ندارد.")

else:

    for index, result in enumerate(results):

        print("\n" + "=" * 50)

        print("Result:", index + 1)

        print("Page:", result["page"])

        print("Distance:", result["distance"])

        print("Text:")

        print(result["text"])
