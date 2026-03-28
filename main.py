from fastapi import FastAPI, Depends, HTTPException, UploadFile
from fastapi.staticfiles import StaticFiles
from sqlalchemy.ext.asyncio import AsyncSession
from schemas import CategoryCreate, CategoryResponse, NewsCreate, NewsResponse
import crud
from database import engine, Base, get_db, MEDIA_DIR

app = FastAPI()

app.mount(f'/{MEDIA_DIR}', StaticFiles(directory='media'), name='media')

async def init_db():
    async with engine.begin() as connection:
        await connection.run_sync(Base.metadata.create_all)

@app.on_event("startup")
async def startup_event():
    await init_db()

@app.post('/category/', response_model=CategoryResponse)
async def create_category(category: CategoryCreate, db: AsyncSession = Depends(get_db)):
    return await crud.create_category(category, db)
@app.get('/category/', response_model=list[CategoryResponse])
async def get_category(db: AsyncSession = Depends(get_db)):
    return await crud.read_category(db)
@app.get('/category/{category_id}/', response_model=CategoryResponse)
async def get_one_category(category_id: int,  db: AsyncSession = Depends(get_db)):
    return await crud.read_category(category_id, db)
@app.put('/category/{category_id}/', response_model=CategoryResponse)
async def update_one_category(category_id: int, category: CategoryCreate, db: AsyncSession = Depends(get_db)):
    return await crud.update_category(category_id, category, db)
@app.post('/category/', response_model=CategoryResponse)
async def create_category(category: CategoryCreate, db: AsyncSession = Depends(get_db)):
    return await crud.create_category(category, db)
@app.delete('/category/{category_id}/', response_model=CategoryResponse)
async def read_one_category(category_id: int,  db: AsyncSession = Depends(get_db)):
    return await crud.read_category(category_id, db)
@app.post('/news/', response_model=NewsResponse)

async def create_news(title: str,
                               category_id : int,
                               image: UploadFile = None,
                               video: UploadFile = None,
                               db: AsyncSession = Depends(get_db)):
    news = NewsCreate(title=title, category_id=category_id)
    return await crud.create_news(news, db, image, video)

@app.get('/news/', response_model=list[NewsResponse])
async def read_news(db: AsyncSession = Depends(get_db)):
    return await crud.read_news(db)
@app.get('/news/{news_id}/', response_model=NewsResponse)
async def read_one_news(news_id: int, db: AsyncSession = Depends(get_db)):
    return await crud.read_one_news(news_id, db)
@app.put('/news/{news_id}/', response_model=NewsResponse)
async def update_one_news(news_id: int, news: NewsCreate, db: AsyncSession = Depends(get_db)):
    return await crud.update_news(news_id, news, db)
@app.delete('/news/{news_id}/')
async def delete_one_news(news_id: int, db: AsyncSession = Depends(get_db)):
    return await crud.delete_news(news_id, db)
