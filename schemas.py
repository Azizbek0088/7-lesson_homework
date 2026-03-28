from pydantic import BaseModel
from typing import Optional


class CategoryCreate(BaseModel):
    name: str

class CategoryResponse(CategoryCreate):
    id: int
    name: str

    class Config:
        from_attributes=True

class NewsCreate(BaseModel):
    title: str
    content: str
    category_id: int
    image: Optional[str] = None
    video: Optional[str] = None

class NewsResponse(NewsCreate):
    id: int
    title: str
    content: str
    category_id: int
    image: Optional[str] = None
    video: Optional[str] = None

    class Config:
        from_attributes = True