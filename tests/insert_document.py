import uuid
import asyncio
from app.models import Document
from app.database import SessionLocal, engine
# generate document id
async def insert_document():
    document_id=uuid.uuid4()
# we create a document object
    document=Document(
    id=document_id,
    original_filename="resume.pdf"
)
    async with SessionLocal() as session:
        session.add(document)
        await session.commit()
    print("Document inserted successfully")
    print(document.id)
    print(document.original_filename)

async def main():
    try:
        await insert_document()
    finally:
        await engine.dispose()


if __name__ == "__main__":
    asyncio.run(main())
