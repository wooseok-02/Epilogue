from sqlalchemy import Column, Integer, String, DateTime, true, ForeignKey, Boolean, func
from sqlalchemy.orm import relationship
from app.models.base import Base

class persona(Base):
    __tablename__ = "personas"

    persona_id = Column(Integer, primary_key=true, index=True, autoincrement=True)
    user_id = Column(Integer, ForeignKey("users.user_id", ondelete="CASCADE"), nullable=False)
    name = Column(String(50), nullable=False)
    gender = Column(Boolean, nullable=False)  # True=여성, False=남성 (스키마에서 변환 가능)
    age_range = Column(String(50), nullable=False)
    mbti = Column(String(4), nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    # 관계 설정
    user = relationship("User", back_populates="personas")