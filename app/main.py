from fastapi import FastAPI, Request, UploadFile, HTTPException, Depends
from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession
from app.database import get_db
from pathlib import Path
import uuid
app = FastAPI(title="DocStream")

@app.get("/health")
def health_check(request: Request):
    return {
        "status": "ok",
        "method": request.method,
        "path": request.url.path
    }

@app.post("/upload/raw")
async def upload_raw(request: Request):

    pdf_bytes = await request.body()

    return {
        "content_type": request.headers.get("content-type"),
        "received_bytes": len(pdf_bytes)
    }

UPLOAD_DIR=Path("uploads")
UPLOAD_DIR.mkdir(exist_ok=True)
@app.post("/upload")
async def upload(file: UploadFile):
    form=await file.read(5)
    if form!=b"%pdf-" :
        raise HTTPException(
            status_code=400,
            detail="only pdfs are accepted"
        )
    await file.seek(0)
    pdf_bytes=await file.read()
    original_filename=file.filename
    document_id=uuid.uuid4()
    storage_filename=f"{document_id}.pdf"
    destination=UPLOAD_DIR/storage_filename
    with open(destination,"wb") as output:
        output.write(pdf_bytes)
    return{
        "filename":file.filename,
        "content_type":file.content_type
    }

