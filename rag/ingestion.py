
import chromadb
import shutil

from pathlib import Path
from sentence_transformers import SentenceTransformer

from main import load_pdf_chunks

from rag.document_manager import (
    prepare_document,
    mark_document_indexed,
    load_registry,
    delete_document
)


MODEL_NAME = "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"

CHROMA_PATH = "./chroma_db"

COLLECTION_NAME = "university_regulations"


_client = None
_collection = None
_embedding_model = None


def get_collection():

    global _client, _collection

    if _collection is None:

        _client = chromadb.PersistentClient(
            path=CHROMA_PATH
        )

        _collection = _client.get_or_create_collection(
            name=COLLECTION_NAME
        )

    return _collection


def get_embedding_model():

    global _embedding_model

    if _embedding_model is None:

        _embedding_model = SentenceTransformer(
            MODEL_NAME
        )

    return _embedding_model


def ingest_document(file_path):

    document, status, file_hash = prepare_document(file_path)

    document_id = document["document_id"]

    if status == "duplicate":

        return {
            "status": "duplicate",
            "document_id": document_id,
            "file_name": document["file_name"],
            "message": "An identical document already exists."
        }

    chunks = load_pdf_chunks(
        file_path,
        document_id
    )

    if not chunks:

        raise ValueError(
            "No readable text found in PDF."
        )

    collection = get_collection()

    existing_records = collection.get(
        where={
            "document_id": document_id
        },
        include=[]
    )

    existing_ids = set(
        existing_records["ids"]
    )

    new_ids = {
        f'{document_id}_chunk_{chunk["chunk_index"]}'
        for chunk in chunks
    }

    if status == "unchanged" and existing_ids == new_ids:

        return {
            "status": "unchanged",
            "document_id": document_id,
            "file_name": document["file_name"],
            "chunk_count": len(chunks),
            "message": "Document is already indexed."
        }

    texts = [
        chunk["text"]
        for chunk in chunks
    ]

    model = get_embedding_model()

    embeddings = model.encode(
        texts,
        show_progress_bar=True
    )

    ids = [
        f'{document_id}_chunk_{chunk["chunk_index"]}'
        for chunk in chunks
    ]

    metadatas = [
        {
            "document_id": chunk["document_id"],
            "file_name": chunk["file_name"],
            "page": chunk["page"],
            "chunk_index": chunk["chunk_index"]
        }
        for chunk in chunks
    ]

    collection.upsert(
        ids=ids,
        documents=texts,
        embeddings=embeddings.tolist(),
        metadatas=metadatas
    )

    stale_ids = list(
        existing_ids - set(ids)
    )

    if stale_ids:

        collection.delete(
            ids=stale_ids
        )

    mark_document_indexed(
        document_id,
        file_hash,
        len(chunks)
    )

    return {
        "status": "indexed",
        "document_id": document_id,
        "file_name": document["file_name"],
        "chunk_count": len(chunks),
        "message": "Document indexed successfully."
    }


def list_documents():

    return load_registry()


def remove_document(document_id):

    documents = load_registry()

    document = next(
        (
            item for item in documents
            if item["document_id"] == document_id
        ),
        None
    )

    if document is None:
        return False

    collection = get_collection()

    collection.delete(
        where={
            "document_id": document_id
        }
    )

    deleted = delete_document(document_id)

    if not deleted:

        raise RuntimeError(
            "Document registry deletion failed."
        )

    file_path = Path(
        document["file_path"]
    )

    upload_root = Path(
        "uploaded_documents"
    ).resolve()

    resolved_path = file_path.resolve()

    if resolved_path.is_relative_to(upload_root):

        if resolved_path.is_file():
            resolved_path.unlink()

        folder = resolved_path.parent

        if folder.is_dir() and not any(folder.iterdir()):
            folder.rmdir()

    return True
