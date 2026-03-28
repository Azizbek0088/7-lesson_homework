
from sqlalchemy.orm import DeclarativeBase
from sqlalchemy.ext.asyncio import async_sessionmaker, create_async_engine
import os


DB_URL = "sqlite:///./news.db"

engine =create_async_engine(DB_URL)
LocalSession = async_sessionmaker(bind=engine)


class Base(DeclarativeBase):
    pass

async def get_db():
    async with LocalSession() as session:
        yield  session

MEDIA_DIR = 'media'
os.makedirs(MEDIA_DIR, exist_ok=True)