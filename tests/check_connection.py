import asyncio

from sqlalchemy import text
from app.database import engine


async def check_connection():
    try:
        async with engine.connect() as connection:
            result = await connection.execute(text("SELECT 1"))
            print("Query result:", result.scalar())
    finally:
        await engine.dispose()


if __name__ == "__main__":
    asyncio.run(check_connection())