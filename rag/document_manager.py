
import hashlib
import json
import uuid

from pathlib import Path


REGISTRY_PATH = Path("documents.json")


def calculate_file_hash(file_path):

    sha256 = hashlib.sha256()

    with open(file_path, "rb") as file:
        for chunk in iter(lambda: file.read(4096), b""):
            sha256.update(chunk)

    return sha256.hexdigest()


def load_registry():

    if not REGISTRY_PATH.exists():
        return []

    with open(REGISTRY_PATH, "r", encoding="utf-8") as file:
        return json.load(file)


def save_registry(documents):

    temp_path = REGISTRY_PATH.with_suffix(".tmp")

    with open(temp_path, "w", encoding="utf-8") as file:
        json.dump(
            documents,
            file,
            ensure_ascii=False,
            indent=4
        )

    temp_path.replace(REGISTRY_PATH)


def prepare_document(file_path):

    path = Path(file_path).resolve()

    if not path.is_file():
        raise FileNotFoundError(file_path)

    file_hash = calculate_file_hash(path)
    documents = load_registry()
    normalized_path = str(path).lower()

    for document in documents:

        existing_path = str(
            Path(document["file_path"]).resolve()
        ).lower()

        if existing_path == normalized_path:

            indexed_hash = document.get("indexed_file_hash")

            if indexed_hash == file_hash:
                return document, "unchanged", file_hash

            if (
                indexed_hash is None
                and document.get("file_hash") == file_hash
            ):
                return document, "legacy", file_hash

            return document, "updated", file_hash

    for document in documents:

        existing_hash = document.get(
            "indexed_file_hash",
            document.get("file_hash")
        )

        if existing_hash == file_hash:
            return document, "duplicate", file_hash

    document = {
        "document_id": str(uuid.uuid4()),
        "file_name": path.name,
        "file_path": str(path),
        "file_hash": file_hash,
        "indexed_file_hash": None,
        "chunk_count": 0
    }

    documents.append(document)
    save_registry(documents)

    return document, "new", file_hash


def mark_document_indexed(document_id, file_hash, chunk_count):

    documents = load_registry()

    for document in documents:

        if document["document_id"] == document_id:

            document["file_hash"] = file_hash
            document["indexed_file_hash"] = file_hash
            document["chunk_count"] = chunk_count

            save_registry(documents)
            return True

    return False


def delete_document(document_id):

    documents = load_registry()

    updated_documents = [
        document for document in documents
        if document["document_id"] != document_id
    ]

    if len(updated_documents) == len(documents):
        return False

    save_registry(updated_documents)

    return True
