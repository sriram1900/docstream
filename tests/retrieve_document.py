import asyncio
import uuid

from app.database import SessionLocal, engine
from app.models import Document

#During retrieval, we need the existing UUID stored in PostgreSQL
document_id = uuid.UUID("8d2eee24-d12e-4cf4-95b9-1b300ca93ce0")
async def retrieve_document():
    async with SessionLocal() as session:
        document = await session.get(Document, document_id)

        if document is None:
            print("Document not found")
        else:
            print(document.id)
            print(document.original_filename)
            print(type(document))
async def main():
    try:
        await retrieve_document()
    finally:
        await engine.dispose()


if __name__ == "__main__":
    asyncio.run(main())