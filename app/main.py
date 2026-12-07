from fastapi import FastAPI,Request
app = FastAPI(title="DocStream")
@app.get("/health")
def health_check(request: Request):
    return {
        "status": "ok",
        "method": request.method,
        "path": request.url.path
    }

