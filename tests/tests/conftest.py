import asyncio

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import delete
from sqlalchemy.engine import make_url
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker
from sqlalchemy.pool import NullPool

from app.database import DATABASE_URL, get_db
from app.main import app
from app.models import Document


# Always target the separate test database.
test_url = make_url(DATABASE_URL).set(database="docstream_test")

if test_url.database != "docstream_test":
    raise RuntimeError("Tests must use docstream_test")

test_engine = create_async_engine(
    test_url,
    poolclass=NullPool
)

TestSessionLocal = async_sessionmaker(
    bind=test_engine,
    expire_on_commit=False
)


async def clear_test_documents():
    async with TestSessionLocal() as session:
        await session.execute(delete(Document))
        await session.commit()


@pytest.fixture
def client(tmp_path, monkeypatch):

    # Start each test with an empty documents table.
    asyncio.run(clear_test_documents())

    # Keep test PDFs outside the real uploads directory.
    monkeypatch.setattr("app.main.UPLOAD_DIR", tmp_path)

    # Give FastAPI a session connected to docstream_test.
    async def override_get_db():
        async with TestSessionLocal() as session:
            yield session

    app.dependency_overrides[get_db] = override_get_db

    try:
        with TestClient(app) as test_client:
            yield test_client
    finally:
        app.dependency_overrides.pop(get_db, None)
        asyncio.run(clear_test_documents())