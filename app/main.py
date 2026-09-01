from fastapi import FastAPI, Depends
import psycopg2
from psycopg2.extras import RealDictCursor
from sqlalchemy.ext.asyncio import AsyncSession
from app.core.database import get_db
from app.models.book import Book
from sqlalchemy import select 

app = FastAPI()

@app.get("/")
def root():
    return {"message": "Hello World"}

@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/books")
async def get_books(database: AsyncSession = Depends(get_db()),page: int=0):
    query = select(Book).limit(10).offset(page * 10)
    books = await database.scalars(query)
    return books.all()
