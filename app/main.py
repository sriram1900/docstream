from fastapi import FastAPI
app = FastAPI(title="DocStream")
@app.get("/health")
def health_check():
    return {"status": "ok", "project": "docstream"}