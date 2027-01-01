
from pydantic import BaseModel
from typing import Optional


# CREATE
class DocumentCreate(BaseModel):

    filename: str
    file_type: str
    status: str = "uploaded"


# UPDATE
class DocumentUpdate(BaseModel):

    filename: Optional[str] = None
    file_type: Optional[str] = None
    status: Optional[str] = None


# RESPONSE
class DocumentResponse(BaseModel):

    id: str
    filename: str
    file_type: str
    status: str
