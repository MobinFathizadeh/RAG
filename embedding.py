from sentence_transformers import SentenceTransformer

import numpy as np


model_name = "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"

model = SentenceTransformer(model_name)


texts = [
    "I love learning artificial intelligence.",
    "من به یادگیری هوش مصنوعی علاقه دارم.",
    "The weather is very cold today."
]


embeddings = model.encode(texts)


similarity_1_2 = np.dot(embeddings[0], embeddings[1]) / (
    np.linalg.norm(embeddings[0]) * np.linalg.norm(embeddings[1])
)

similarity_1_3 = np.dot(embeddings[0], embeddings[2]) / (
    np.linalg.norm(embeddings[0]) * np.linalg.norm(embeddings[2])
)


print("Similarity between text 1 and text 2:", similarity_1_2)

print("Similarity between text 1 and text 3:", similarity_1_3)