# OptiExtract File Uploader and Tracker

A full-stack web application for file uploading and tracking, built as part of the OptiExtract internship take-home assignment.

## Features

- **File Upload**: Upload any type of file (PDF, images, text, etc.) through a modern web interface
- **Drag & Drop**: Intuitive drag-and-drop file upload functionality
- **File History**: View all uploaded files with metadata (filename, size, upload date)
- **Local Storage**: Files stored securely with UUID-based naming to prevent conflicts
- **Database Tracking**: SQLite database stores file metadata for easy retrieval
- **RESTful API**: FastAPI backend with automatic documentation

## Technology Stack

### Backend
- **FastAPI**: Modern, high-performance Python web framework
- **SQLAlchemy**: SQL toolkit and ORM for database operations
- **Uvicorn**: ASGI server for running the application
- **SQLite**: Lightweight, file-based database

### Frontend
- **HTML/CSS/JavaScript**: Clean, responsive user interface
- **Fetch API**: Modern AJAX calls for backend communication
- **Responsive Design**: Works on desktop, tablet, and mobile devices

## Quick Start

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

### Installation & Running

1. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Run the application:**
   ```bash
   python -m uvicorn backend.main:app --reload
   ```

3. **Access the application:**
   - Upload Page: http://localhost:8000/static/upload.html
   - File History: http://localhost:8000/static/history.html
   - API Docs: http://localhost:8000/docs

## Project Structure

```
OptiExtract/
├── backend/
│   ├── main.py              # FastAPI application and routes
│   ├── database.py          # Database configuration
│   ├── models.py            # SQLAlchemy ORM models
│   └── schemas.py           # Pydantic schemas
├── frontend/
│   ├── upload.html          # File upload page
│   ├── history.html         # File history page
│   └── styles.css           # CSS styles
├── uploaded_files/          # Uploaded file storage
├── requirements.txt         # Python dependencies
├── DOCUMENTATION.md         # Detailed documentation
└── README.md               # This file
```

## API Endpoints

### POST /upload-document
Upload a file and store its metadata.

**Request:**
- Method: POST
- Content-Type: multipart/form-data
- Body: file (binary)

**Response:**
```json
{
  "message": "File uploaded successfully",
  "file_id": 1,
  "original_filename": "document.pdf",
  "system_filename": "uuid-here.pdf",
  "file_size_bytes": 12345
}
```

### GET /files
Retrieve all uploaded file metadata.

**Response:**
```json
[
  {
    "id": 1,
    "original_filename": "document.pdf",
    "system_filename": "uuid-here.pdf",
    "file_size_bytes": 12345,
    "uploaded_at": "2025-11-01T12:00:00"
  }
]
```

## Documentation

For detailed information about:
- Complete setup instructions
- Design choices and rationale
- System architecture
- Challenges and solutions

Please see [DOCUMENTATION.md](DOCUMENTATION.md)

## Testing

The application has been tested with:
- File upload functionality (various file types)
- File metadata retrieval
- Database persistence
- Local file storage
- Frontend-backend integration
- Error handling

## Assignment Requirements

This project fulfills all requirements of the OptiExtract internship take-home assignment:

### Core Requirements
- ✅ FastAPI backend with SQLAlchemy ORM
- ✅ SQLite database for metadata storage
- ✅ POST /upload-document endpoint
- ✅ Local file storage with UUID-based naming
- ✅ Database storage of file metadata
- ✅ GET /files endpoint
- ✅ Upload page with file input and status display
- ✅ History page with table display
- ✅ Full-stack integration

### Documentation
- ✅ DOCUMENTATION.md with setup guide (written without AI)
- ✅ Project overview and rationale
- ✅ Design choices explanation
- ✅ Challenges and solutions
- ✅ requirements.txt with dependencies

### Code Quality
- ✅ Clean, well-structured code
- ✅ Clear variable names
- ✅ Separation of concerns
- ✅ Comprehensive comments
- ✅ Error handling
- ✅ Type hints and docstrings

## Author

Submission for OptiExtract Internship Take-Home Assignment

## License

This project is created for the OptiExtract internship application.
