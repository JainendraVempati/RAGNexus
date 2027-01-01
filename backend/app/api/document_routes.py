
import logging

from fastapi import APIRouter, HTTPException
from pymongo.errors import PyMongoError

from backend.app.database.mongodb import (
    insert_document,
    find_document,
    find_documents,
    update_document,
    delete_document
)

from backend.app.schemas.document_schema import (
    DocumentCreate,
    DocumentUpdate,
    DocumentResponse
)


# LOGGING
logger = logging.getLogger(__name__)


router = APIRouter(prefix="/documents",tags=["Documents"])


# CREATE
@router.post("/")
def create_document(document: DocumentCreate):

    try:
        result = insert_document("documents",document.model_dump())
        return {
            "message": "Document created successfully",
            "id": result
        }

    except (PyMongoError, RuntimeError) as error:
        logger.error(f"Document creation failed: {error}")
        raise HTTPException(status_code=500,detail="Database error while creating document")


# READ ONE
@router.get("/{filename}", response_model=DocumentResponse)
def get_document(filename: str):

    try:

        result = find_document("documents",{"filename": filename})

        if result is None:
            raise HTTPException(status_code=404,
                detail="Document not found"
            )

        result["id"] = str(result.pop("_id"))

        return result

    except HTTPException:
        raise

    except (PyMongoError, RuntimeError) as error:

        logger.error(f"Document retrieval failed: {error}")
        raise HTTPException(status_code=500,detail="Database error while retrieving document")


# READ ALL
@router.get("/", response_model=list[DocumentResponse])
def get_all_documents():

    try:

        results = find_documents("documents",{})
        for document in results:
            document["id"] = str(document.pop("_id"))

        return results

    except (PyMongoError, RuntimeError) as error:

        logger.error(f"Documents retrieval failed: {error}")

        raise HTTPException(status_code=500,detail="Database error while retrieving documents")


# UPDATE
@router.put("/{filename}")
def edit_document(filename: str, update_data: DocumentUpdate):

    data = update_data.model_dump(exclude_unset=True,exclude_none=True)

    if not data:
        raise HTTPException(status_code=400,detail="No update fields provided")

    try:

        result = update_document("documents",{"filename": filename},data)

        if result == 0:
            raise HTTPException(status_code=404,detail="Document not found")

        return {
            "message": "Document updated successfully",
            "matched_count": result
        }

    except HTTPException:
        raise

    except (PyMongoError, RuntimeError) as error:

        logger.error(f"Document update failed: {error}")

        raise HTTPException(
            status_code=500,
            detail="Database error while updating document"
        )


# DELETE
@router.delete("/{filename}")
def remove_document(filename: str):

    try:

        result = delete_document("documents",{"filename": filename})

        if result == 0:
            raise HTTPException(status_code=404,detail="Document not found")

        return {
            "message": "Document deleted successfully"
        }

    except HTTPException:
        raise

    except (PyMongoError, RuntimeError) as error:
        logger.error(f"Document deletion failed: {error}")
        raise HTTPException(status_code=500,detail="Database error while deleting document")
