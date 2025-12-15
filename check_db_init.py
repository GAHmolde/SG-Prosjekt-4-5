import asyncio
from backend.database import Base, engine, get_db
from backend.models import user, document, summary, flashcard # Import all models

async def check_db_initialization():
    async with engine.begin() as conn:
        print("Attempting to create all database tables...")
        await conn.run_sync(Base.metadata.create_all)
        print("Database tables created successfully (or already exist).")

if __name__ == "__main__":
    asyncio.run(check_db_initialization())