from sqlalchemy import Column, Integer, String, DateTime, func
from sqlalchemy.orm import relationship
from app.models.base import Base

class User(Base):
    __tablename__ = "users"

    user_id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    email = Column(String(255), unique=True, nullable=False, index=True)
    password = Column(String(255), nullable=False)  # 해싱해서 저장할 예정
    nickname = Column(String(50), unique=True, nullable=False)
    name = Column(String(50), nullable=False)
    age = Column(Integer, nullable=False)
    mbti = Column(String(4), nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    # 관계 설정 (User 1 → N Personas, Episodes)
    personas = relationship("Persona", back_populates="user", cascade="all, delete")
    episodes = relationship("Episode", back_populates="user", cascade="all, delete")