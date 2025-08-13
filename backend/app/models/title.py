from sqlalchemy import Column, Integer, String, Text, Date, DateTime, ForeignKey, func
from sqlalchemy.orm import relationship
from app.models.base import Base

class Title(Base):
    __tablename__ = "titles"

    title_id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    episode_id = Column(Integer, ForeignKey("episodes.episode_id", ondelete="CASCADE"), nullable=False)
    text_name = Column(String(255), nullable=False)
    talk = Column(Text, nullable=False)
    summary = Column(Text, nullable=True)  # 요약은 선택적으로 있을 수도 있음
    time = Column(Date, nullable=False)    # 사용자가 기록한 날짜
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    # 관계 설정
    episode = relationship("Episode", back_populates="titles")