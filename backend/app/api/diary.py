from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from datetime import datetime

from app.models.diary import DiaryCreate, DiaryResponse, DiaryEntry
from app.services.emotion_analyzer import EmotionAnalyzer
from app.utils.database import get_db

router = APIRouter()
emotion_analyzer = EmotionAnalyzer()

@router.post("/diary", response_model=DiaryResponse)
async def create_diary_entry(
    diary: DiaryCreate,
    db: Session = Depends(get_db)
):
    """새로운 일기 항목을 생성하고 감정을 분석합니다."""
    
    # 감정 분석 수행
    emotion_analysis = await emotion_analyzer.analyze_emotion(diary.content)
    
    # 이미지 생성
    image_url = await emotion_analyzer.generate_emotion_image(emotion_analysis.image_prompt)
    
    # 데이터베이스에 저장
    db_diary = DiaryEntry(
        content=diary.content,
        date=diary.date or datetime.utcnow(),
        emotion_score=emotion_analysis.emotion_score,
        emotion_label=emotion_analysis.emotion_label,
        emotion_confidence=emotion_analysis.emotion_confidence,
        emotion_details=emotion_analysis.emotion_details,
        image_url=image_url
    )
    
    db.add(db_diary)
    db.commit()
    db.refresh(db_diary)
    
    return db_diary

@router.get("/diary", response_model=List[DiaryResponse])
async def get_diary_entries(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db)
):
    """일기 항목 목록을 조회합니다."""
    entries = db.query(DiaryEntry).offset(skip).limit(limit).all()
    return entries

@router.get("/diary/{entry_id}", response_model=DiaryResponse)
async def get_diary_entry(
    entry_id: int,
    db: Session = Depends(get_db)
):
    """특정 일기 항목을 조회합니다."""
    entry = db.query(DiaryEntry).filter(DiaryEntry.id == entry_id).first()
    if entry is None:
        raise HTTPException(status_code=404, detail="Diary entry not found")
    return entry

@router.delete("/diary/{entry_id}")
async def delete_diary_entry(
    entry_id: int,
    db: Session = Depends(get_db)
):
    """일기 항목을 삭제합니다."""
    entry = db.query(DiaryEntry).filter(DiaryEntry.id == entry_id).first()
    if entry is None:
        raise HTTPException(status_code=404, detail="Diary entry not found")
    
    db.delete(entry)
    db.commit()
    return {"message": "Diary entry deleted successfully"}

@router.get("/diary/emotions/summary")
async def get_emotion_summary(db: Session = Depends(get_db)):
    """감정 통계 요약을 제공합니다."""
    entries = db.query(DiaryEntry).all()
    
    if not entries:
        return {"message": "No diary entries found"}
    
    # 감정별 통계
    emotion_counts = {}
    total_score = 0
    
    for entry in entries:
        if entry.emotion_label:
            emotion_counts[entry.emotion_label] = emotion_counts.get(entry.emotion_label, 0) + 1
        if entry.emotion_score:
            total_score += entry.emotion_score
    
    avg_score = total_score / len(entries) if entries else 0
    
    return {
        "total_entries": len(entries),
        "average_emotion_score": round(avg_score, 2),
        "emotion_distribution": emotion_counts,
        "most_common_emotion": max(emotion_counts.items(), key=lambda x: x[1])[0] if emotion_counts else None
    }




