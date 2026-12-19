from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import sessionmaker
from sqlalchemy import text
from .models import Base

DATABASE_URL = "sqlite+aiosqlite:///./drive_health.db"
engine = create_async_engine(DATABASE_URL)
AsyncSessionLocal = sessionmaker(engine, class_=AsyncSession, expire_on_commit=False)

async def init_db():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
        # SQLite create_all does not add columns to existing tables.
        result = await conn.execute(text("PRAGMA table_info(files)"))
        existing = {row[1] for row in result.fetchall()}
        migrations = {
            "permission_details": "ALTER TABLE files ADD COLUMN permission_details JSON",
            "web_view_link": "ALTER TABLE files ADD COLUMN web_view_link VARCHAR",
            "drive_id": "ALTER TABLE files ADD COLUMN drive_id VARCHAR",
        }
        for column, statement in migrations.items():
            if column not in existing:
                await conn.execute(text(statement))
