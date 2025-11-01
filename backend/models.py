"""
SQLAlchemy ORM models for file metadata storage.
"""
from sqlalchemy import Column, Integer, String, DateTime
from datetime import datetime
from backend.database import Base


class FileMetadata(Base):
    """
    Model representing file metadata in the database.

    Stores information about uploaded files including original filename,
    system-generated unique filename, file size, and upload timestamp.
    """
    __tablename__ = "file_metadata"

    # Primary key - auto-incrementing integer ID
    id = Column(Integer, primary_key=True, index=True)

    # Original filename provided by the user
    original_filename = Column(String, nullable=False, index=True)

    # System-generated unique filename (UUID-based) used for local storage
    system_filename = Column(String, nullable=False, unique=True, index=True)

    # File size in bytes
    file_size_bytes = Column(Integer, nullable=False)

    # Timestamp when the file was uploaded (automatically set to current time)
    uploaded_at = Column(DateTime, default=datetime.utcnow, nullable=False)

    def __repr__(self):
        return f"<FileMetadata(id={self.id}, original_filename='{self.original_filename}', system_filename='{self.system_filename}')>"
