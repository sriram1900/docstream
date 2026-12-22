import os
from dotenv import load_dotenv
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker
load_dotenv()
DATABASE_URL = os.getenv("DATABASE_URL")
if not DATABASE_URL:
    raise RuntimeError("DATABASE_URL is not configured")

engine = create_async_engine(DATABASE_URL)

#creating a session factory
SessionLocal = async_sessionmaker(
    bind=engine,
    expire_on_commit=False
)
#Managing session lifetime
async def get_db():
    async with SessionLocal() as session:
        yield session