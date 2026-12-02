def create_chunks(text, chunk_size=500, overlap=50):

    chunks = []

    start = 0

    while start < len(text):

        end = min(start + chunk_size, len(text))

        if end < len(text):
            space_position = text.rfind(" ", start, end)

            if space_position > start:
                end = space_position

        chunk = text[start:end].strip()

        if chunk:
            chunks.append(chunk)

        if end == len(text):
            break

        start = max(0, end - overlap)

        next_space = text.find(" ", start, end)

        if next_space != -1:
            start = next_space + 1

    return chunks



def create_sentence_chunks(text, chunk_size=500):

    sentences = text.split(".")

    chunks = []

    current_chunk = ""

    for sentence in sentences:

        sentence = sentence.strip()

        if not sentence:
            continue

        sentence += "."

        if len(current_chunk) + len(sentence) <= chunk_size:

            current_chunk += sentence + " "

        else:

            if current_chunk:
                chunks.append(current_chunk.strip())

            current_chunk = sentence + " "

    if current_chunk:
        chunks.append(current_chunk.strip())

    return chunks