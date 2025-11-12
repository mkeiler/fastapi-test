# Event Records Manager

A FastAPI application that processes XLS/XLSX files containing event records and displays them in a web interface.

## Features

- Upload and process XLS/XLSX files
- Store event records in SQLite database
- Display records in a responsive web interface
- AJAX-based frontend for smooth user experience
- Delete all records functionality

## Data Structure

The application expects XLS/XLSX files with the following columns:
- **Academic Registration**: Student or participant registration number
- **Name**: Full name of the participant
- **Event Date**: Date of the event (supports multiple date formats)
- **Event Type**: Type or category of the event
- **Message**: Additional notes or messages (optional)

## Installation

1. Install Python dependencies:
```bash
pip install -r requirements.txt
```

## Running the Application

1. Start the FastAPI server:
```bash
python main.py
```

Or use uvicorn directly:
```bash
uvicorn main:app --reload
```

2. Open your browser and navigate to:
```
http://localhost:8000
```

## API Endpoints

- `GET /` - Main web interface
- `POST /upload/` - Upload and process XLS/XLSX file
- `GET /records/` - Get all event records (supports pagination)
- `DELETE /records/` - Delete all records
- `GET /health` - Health check endpoint

## Usage

1. Open the web interface in your browser
2. Click "Choose File" and select an XLS/XLSX file with the required columns
3. Click "Upload & Process" to upload and store the records
4. View the processed records in the table below
5. Use "Clear All Records" to delete all records from the database

## File Format Example

Your Excel file should have headers in the first row:

| Academic Registration | Name | Event Date | Event Type | Message |
|----------------------|------|------------|------------|---------|
| 2023001 | John Doe | 2024-01-15 | Workshop | Attended |
| 2023002 | Jane Smith | 2024-01-16 | Seminar | Completed |

Supported date formats: `YYYY-MM-DD`, `DD/MM/YYYY`

## Project Structure

```
fastapi-test/
├── main.py              # FastAPI application and routes
├── database.py          # Database configuration
├── models.py            # SQLAlchemy models
├── schemas.py           # Pydantic schemas
├── file_processor.py    # XLS file processing logic
├── requirements.txt     # Python dependencies
├── static/
│   └── index.html      # Frontend interface
└── uploads/            # Temporary upload directory
```

## Technologies Used

- **Backend**: FastAPI, SQLAlchemy, Python
- **Frontend**: HTML, CSS, JavaScript (AJAX)
- **Database**: SQLite
- **File Processing**: openpyxl
