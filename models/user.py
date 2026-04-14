from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from db import Base


class User(Base):
    __tablename__ = 'users'

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True)
    email = Column(String, unique=True, index=True)

    tasks = relationship("Task", back_populates="user")
    profile = relationship("Profile", back_populates="user", uselist=False)

    def __repr__(self):
        return f"User(id={self.id}, username={self.username}, email={self.email})"