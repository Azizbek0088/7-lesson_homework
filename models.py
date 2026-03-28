from sqlalchemy import String, ForeignKey
from sqlalchemy.orm import relationship, Mapped, mapped_column
from database import Base
from typing import Optional


class Category(Base):
    __tablename__ = "categories"

    id: Mapped[int]=mapped_column(primary_key=True)
    name: Mapped[int]=mapped_column(String(250))
    news = relationship("News", back_populates="category")

class News(Base):
    __tablename__ = "news"


    id: Mapped[int]=mapped_column(primary_key=True)
    title: Mapped[str]=mapped_column(String(200))
    content: Mapped[str]=mapped_column(String(200))
    image: Mapped[Optional[str]]=mapped_column(nullable=True)
    video: Mapped[Optional[str]]=mapped_column(nullable=True)
    pdf_file :Mapped[Optional[str]]=mapped_column(nullable=True)


    category_id = Mapped[int]=mapped_column(ForeignKey("categories.id"))
    category = relationship("Category", back_populates="news")