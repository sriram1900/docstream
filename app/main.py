from fastapi import FastAPI, Request, UploadFile, HTTPException, Depends
from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession
from app.database import get_db
from pathlib import Path
import uuid
from app.models import Document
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

@app.post("/upload",status_code=201)
async def upload(file: UploadFile,
                  db: AsyncSession = Depends(get_db)
                  ):
    form=await file.read(5)
    if form!=b"%PDF-" :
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
    document=Document(
        id=document_id,
        original_filename=original_filename,
        storage_path=str(destination),
        content_type="application/pdf",
        size_bytes=len(pdf_bytes),
        status="STORED"
    )
    db.add(document)
    await db.commit()
    return {
    "document_id": document.id,
    "filename": document.original_filename,
    "size_bytes": document.size_bytes,
    "status": document.status
    }
@app.get("/documents/{document_id}")
async def get_document(
    document_id: uuid.UUID,
    db: AsyncSession = Depends(get_db)
):
    document = await db.get(Document, document_id)

    if document is None:
        raise HTTPException(
            status_code=404,
            detail="Document not found"
        )

    return {
        "document_id": document.id,
        "filename": document.original_filename,
        "content_type": document.content_type,
        "size_bytes": document.size_bytes,
        "status": document.status
    }

