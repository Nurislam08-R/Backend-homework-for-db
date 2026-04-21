from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from db import Base


class Category(Base):
    __tablename__ = 'categories'

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, unique=True, index=True)
    description = Column(String)

    def __repr__(self):
        return f"Category(id={self.id}, name={self.name})"
