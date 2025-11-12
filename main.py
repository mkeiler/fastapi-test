from fastapi import FastAPI, File, UploadFile, Depends, HTTPException
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from sqlalchemy.orm import Session
from typing import List
import os
import shutil

from database import engine, get_db, Base
from models import EventRecord
from schemas import EventRecord as EventRecordSchema
from file_processor import process_xls_file

# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Event Records Manager", version="1.0.0")

# Create uploads directory if it doesn't exist
UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)


@app.get("/", response_class=HTMLResponse)
async def read_root():
    """Serve the frontend HTML page"""
    with open("static/index.html", "r") as f:
        return f.read()


@app.post("/upload/")
async def upload_file(file: UploadFile = File(...), db: Session = Depends(get_db)):
    """
    Upload and process XLS/XLSX file containing event records.
    Expected columns: academic_registration, name, event_date, event_type, message
    """
    # Validate file extension
    if not file.filename.endswith(('.xls', '.xlsx')):
        raise HTTPException(status_code=400, detail="Only XLS/XLSX files are allowed")

    # Save uploaded file temporarily
    file_path = os.path.join(UPLOAD_DIR, file.filename)
    try:
        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

        # Process the file
        records_data = process_xls_file(file_path)

        # Store records in database
        records_created = 0
        for record_data in records_data:
            db_record = EventRecord(**record_data)
            db.add(db_record)
            records_created += 1

        db.commit()

        # Clean up uploaded file
        os.remove(file_path)

        return JSONResponse(
            content={
                "message": f"Successfully processed {records_created} records",
                "records_count": records_created,
                "filename": file.filename
            },
            status_code=200
        )

    except Exception as e:
        # Clean up file if it exists
        if os.path.exists(file_path):
            os.remove(file_path)
        raise HTTPException(status_code=500, detail=f"Error processing file: {str(e)}")


@app.get("/records/", response_model=List[EventRecordSchema])
async def get_records(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """Get all event records from database"""
    records = db.query(EventRecord).offset(skip).limit(limit).all()
    return records


@app.delete("/records/")
async def delete_all_records(db: Session = Depends(get_db)):
    """Delete all event records from database"""
    try:
        count = db.query(EventRecord).delete()
        db.commit()
        return {"message": f"Deleted {count} records"}
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=f"Error deleting records: {str(e)}")


@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
