from chunking import create_sentence_chunks

text = """
Python is a programming language.
It is easy to learn.
Python is used in artificial intelligence.
It is also used in data science.
"""

chunks = create_sentence_chunks(text, chunk_size=75)

print("Total chunks:", len(chunks))

for index, chunk in enumerate(chunks):

    print("\nChunk:", index + 1)
    print(chunk)
    print("Characters:", len(chunk))