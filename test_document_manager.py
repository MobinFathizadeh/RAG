from rag.document_manager import register_document


document, created = register_document(
    "Computer Networking A Top-Down Approach, Global Edition, 8th Edition-James Kurose, Keith Ross-9781292405469-Pearson-EBooksWorld.ir.pdf"
)


print("Document:", document)

print("Created:", created)