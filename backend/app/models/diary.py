from sqlalchemy import Column, Integer, String, Text, DateTime, Float, JSON
from sqlalchemy.ext.declarative import declarative_base
from datetime import datetime
from pydantic import BaseModel
from typing import Optional, List

Base = declarative_base()

class DiaryEntry(Base):
    __tablename__ = "diary_entries"
    
    id = Column(Integer, primary_key=True, index=True)
    date = Column(DateTime, default=datetime.utcnow, index=True)
    content = Column(Text, nullable=False)
    emotion_score = Column(Float, nullable=True)
    emotion_label = Column(String(50), nullable=True)
    emotion_confidence = Column(Float, nullable=True)
    emotion_details = Column(JSON, nullable=True)  # 감정 세부 정보
    image_url = Column(String(500), nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

# Pydantic 모델
class DiaryCreate(BaseModel):
    content: str
    date: Optional[datetime] = None

class DiaryResponse(BaseModel):
    id: int
    date: datetime
    content: str
    emotion_score: Optional[float] = None
    emotion_label: Optional[str] = None
    emotion_confidence: Optional[float] = None
    emotion_details: Optional[dict] = None
    image_url: Optional[str] = None
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True

class EmotionAnalysis(BaseModel):
    emotion_label: str
    emotion_score: float
    emotion_confidence: float
    emotion_details: dict
    image_prompt: str




