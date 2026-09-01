from sqlalchemy.ext.asyncio import async_sessionmaker, create_async_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker
from sqlalchemy import create_engine

from app.core.config import settings

if settings.testing:
    engine = create_engine(str(settings.database_url), echo=settings.debug)
    SessionLocal = sessionmaker(engine)
else:
    engine = create_async_engine(str(settings.database_url), echo=settings.debug)
    SessionLocal = async_sessionmaker(engine)

class Base(DeclarativeBase):
    pass

async def get_db():
    async with SessionLocal() as session:
        try:
            yield session
        finally:
            await session.close()