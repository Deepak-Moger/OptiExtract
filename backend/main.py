"""
FastAPI main application with file upload and retrieval endpoints.
"""
import os
import uuid
import shutil
from pathlib import Path
from typing import List

from fastapi import FastAPI, File, UploadFile, Depends, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from sqlalchemy.orm import Session

from backend.database import engine, get_db, Base
from backend.models import FileMetadata
from backend.schemas import FileMetadataResponse, UploadResponse

# Create database tables
Base.metadata.create_all(bind=engine)

# Initialize FastAPI application
app = FastAPI(
    title="OptiExtract File Uploader",
    description="File upload service with metadata tracking",
    version="1.0.0"
)

# Configure CORS to allow frontend to communicate with backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify exact origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Directory for storing uploaded files
UPLOAD_DIRECTORY = Path("uploaded_files")
UPLOAD_DIRECTORY.mkdir(exist_ok=True)

# Mount frontend static files
app.mount("/static", StaticFiles(directory="frontend"), name="static")


@app.post("/upload-document", response_model=UploadResponse, status_code=status.HTTP_201_CREATED)
async def upload_document(
    file: UploadFile = File(...),
    db: Session = Depends(get_db)
):
    """
    Upload a file and store its metadata in the database.

    Args:
        file: The uploaded file from the client
        db: Database session dependency

    Returns:
        UploadResponse with file metadata and success message

    Raises:
        HTTPException: If file upload or database operations fail
    """
    try:
        # Generate unique system filename using UUID to prevent naming conflicts
        file_extension = Path(file.filename).suffix
        system_filename = f"{uuid.uuid4()}{file_extension}"
        file_path = UPLOAD_DIRECTORY / system_filename

        # Save file to local storage
        # Using shutil.copyfileobj for efficient file copying
        with file_path.open("wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

        # Get file size
        file_size = file_path.stat().st_size

        # Create database record with file metadata
        file_metadata = FileMetadata(
            original_filename=file.filename,
            system_filename=system_filename,
            file_size_bytes=file_size
        )

        # Add to database and commit transaction
        db.add(file_metadata)
        db.commit()
        db.refresh(file_metadata)

        return UploadResponse(
            message="File uploaded successfully",
            file_id=file_metadata.id,
            original_filename=file_metadata.original_filename,
            system_filename=file_metadata.system_filename,
            file_size_bytes=file_metadata.file_size_bytes
        )

    except Exception as e:
        # Rollback database changes if error occurs
        db.rollback()

        # Clean up file if it was saved but database operation failed
        if file_path.exists():
            file_path.unlink()

        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"File upload failed: {str(e)}"
        )
    finally:
        # Ensure the uploaded file is closed
        file.file.close()


@app.get("/files", response_model=List[FileMetadataResponse])
async def get_files(db: Session = Depends(get_db)):
    """
    Retrieve all file metadata records from the database.

    Args:
        db: Database session dependency

    Returns:
        List of FileMetadataResponse objects containing all file records

    Raises:
        HTTPException: If database query fails
    """
    try:
        # Query all file metadata records, ordered by upload time (newest first)
        files = db.query(FileMetadata).order_by(FileMetadata.uploaded_at.desc()).all()
        return files

    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to retrieve files: {str(e)}"
        )


@app.get("/")
async def root():
    """
    Root endpoint - returns basic API information.
    """
    return {
        "message": "OptiExtract File Uploader API",
        "endpoints": {
            "POST /upload-document": "Upload a file",
            "GET /files": "Get all uploaded files metadata",
            "GET /static/upload.html": "Upload page",
            "GET /static/history.html": "File history page"
        }
    }


if __name__ == "__main__":
    import uvicorn
    # Run the application on localhost:8000
    uvicorn.run(app, host="0.0.0.0", port=8000)
