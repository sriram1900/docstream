from fastapi import FastAPI,Request,UploadFile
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
@app.post("/upload")
async def upload(file: UploadFile):
    return{
        "filename":file.filename,
        "content_type":file.content_type
    }
