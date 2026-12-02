import chromadb
from sentence_transformers import SentenceTransformer


MODEL_NAME = "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"

CHROMA_PATH = "./chroma_db"

COLLECTION_NAME = "university_regulations"

DISTANCE_THRESHOLD = 25.0


embedding_model = SentenceTransformer(MODEL_NAME)

client = chromadb.PersistentClient(
    path=CHROMA_PATH
)

collection = client.get_collection(
    name=COLLECTION_NAME
)


def retrieve(question, n_results=5, document_id=None):

    question_embedding = embedding_model.encode(question).tolist()

    total_chunks = collection.count()

    if total_chunks == 0:
        return []

    n_results = min(n_results, total_chunks)

    query_params = {
        "query_embeddings": [question_embedding],
        "n_results": n_results
    }

    if document_id is not None:

        query_params["where"] = {
            "document_id": document_id
        }

    results = collection.query(**query_params)

    distances = results["distances"][0]

    relevant_results = []

    for index, distance in enumerate(distances):

        if distance <= DISTANCE_THRESHOLD:

            metadata = results["metadatas"][0][index]

            relevant_results.append({
                "document_id": metadata["document_id"],
                "file_name": metadata["file_name"],
                "page": metadata["page"],
                "chunk_index": metadata["chunk_index"],
                "text": results["documents"][0][index],
                "distance": distance
            })

    return relevant_results