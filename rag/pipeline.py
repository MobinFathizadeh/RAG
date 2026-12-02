
from rag.retriever import retrieve
from rag.generator import generate_answer


def answer_question(question, document_id=None):

    retrieved_results = retrieve(
        question=question,
        document_id=document_id
    )

    if not retrieved_results:

        return {
            "answer": "اطلاعات کافی در اسناد برای پاسخ به این سؤال وجود ندارد.",
            "sources": []
        }

    context = ""

    for result in retrieved_results:

        context += f"""
Source file: {result["file_name"]}
Source page: {result["page"]}

{result["text"]}

"""

    answer = generate_answer(
        question,
        context
    )

    sources = []

    seen_sources = set()

    for result in retrieved_results:

        source_key = (
            result["document_id"],
            result["page"]
        )

        if source_key not in seen_sources:

            sources.append({
                "document_id": result["document_id"],
                "file_name": result["file_name"],
                "page": result["page"]
            })

            seen_sources.add(source_key)

    return {
        "answer": answer,
        "sources": sources
    }
