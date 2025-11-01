"""
Pydantic schemas for request/response validation.
"""
from pydantic import BaseModel
from datetime import datetime


class FileMetadataResponse(BaseModel):
    """
    Response schema for file metadata.
    Used when returning file information to the client.
    """
    id: int
    original_filename: str
    system_filename: str
    file_size_bytes: int
    uploaded_at: datetime

    class Config:
        # Enable ORM mode to allow creating Pydantic models from SQLAlchemy models
        from_attributes = True


class UploadResponse(BaseModel):
    """
    Response schema for successful file upload.
    """
    message: str
    file_id: int
    original_filename: str
    system_filename: str
    file_size_bytes: int
