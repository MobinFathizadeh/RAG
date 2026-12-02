
from pathlib import Path
from uuid import uuid4

from fastapi import APIRouter, HTTPException, UploadFile, File
from pydantic import BaseModel, Field

from rag.pipeline import answer_question
from rag.ingestion import (
    list_documents,
    remove_document,
    ingest_document
)


router = APIRouter()

UPLOAD_DIR = Path("uploaded_documents")
MAX_FILE_SIZE = 25 * 1024 * 1024


class AskRequest(BaseModel):

    question: str = Field(
        min_length=3,
        max_length=1000
    )

    document_id: str | None = None


@router.get("/test")
def test_api():

    return {
        "message": "API routes are working."
    }


@router.post("/ask")
def ask_question(request: AskRequest):

    try:

        return answer_question(
            question=request.question,
            document_id=request.document_id
        )

    except Exception as error:

        raise HTTPException(
            status_code=500,
            detail=str(error)
        )


@router.get("/documents")
def get_documents():

    return {
        "documents": list_documents()
    }


@router.delete("/documents/{document_id}")
def delete_document_api(document_id: str):

    try:

        deleted = remove_document(document_id)

        if not deleted:

            raise HTTPException(
                status_code=404,
                detail="Document not found."
            )

        return {
            "message": "Document deleted successfully.",
            "document_id": document_id
        }

    except HTTPException:
        raise

    except Exception as error:

        raise HTTPException(
            status_code=500,
            detail=str(error)
        )


@router.post("/documents/upload")
def upload_document(file: UploadFile = File(...)):

    original_name = (file.filename or "").replace("\\", "/").split("/")[-1]

    if not original_name.lower().endswith(".pdf"):

        raise HTTPException(
            status_code=400,
            detail="Only PDF files are allowed."
        )

    try:

        content = file.file.read(MAX_FILE_SIZE + 1)

        if len(content) > MAX_FILE_SIZE:

            raise HTTPException(
                status_code=413,
                detail="File size must not exceed 25 MB."
            )

        if b"%PDF-" not in content[:1024]:

            raise HTTPException(
                status_code=400,
                detail="The uploaded file is not a valid PDF."
            )

        document_folder = UPLOAD_DIR / str(uuid4())

        document_folder.mkdir(
            parents=True,
            exist_ok=False
        )

        file_path = document_folder / original_name

        file_path.write_bytes(content)

        result = ingest_document(str(file_path))

        return {
            "message": "Upload processed successfully.",
            "file_name": original_name,
            **result
        }

    except HTTPException:
        raise

    except Exception as error:

        raise HTTPException(
            status_code=500,
            detail=str(error)
        )

    finally:

        file.file.close()
