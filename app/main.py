from fastapi import FastAPI,Request,UploadFile
from pathlib import Path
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
    pdf_bytes=await file.read()
    destination=UPLOAD_DIR/"upload.pdf"
    with open(destination,"wb") as output:
        output.write(pdf_bytes)
    return{
        "filename":file.filename,
        "content_type":file.content_type
    }

