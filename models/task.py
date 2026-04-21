from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from db import Base


class Task(Base):
    __tablename__ = 'tasks'

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, index=True)
    description = Column(String)
    status = Column(String, nullable=False, default="pending")
    priority = Column(String, default="low")

    user_id = Column(Integer, ForeignKey('users.id'))

    user = relationship("User", back_populates="tasks")

    def __repr__(self):
        return f"Task(id={self.id}, title={self.title}, status={self.status}, user_id={self.user_id})"
