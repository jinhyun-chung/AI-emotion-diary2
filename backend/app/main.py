from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
import os
from dotenv import load_dotenv

from app.api import diary
from app.models.diary import Base
from app.utils.database import engine

# 환경 변수 로드
load_dotenv()

# 데이터베이스 테이블 생성
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="AI Emotion Diary API",
    description="AI를 활용한 감성 일기장 백엔드 API",
    version="1.0.0"
)

# CORS 설정
app.add_middleware(
    CORSMiddleware,
    allow_origins=os.getenv("ALLOWED_ORIGINS", "http://localhost:5173").split(","),
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# API 라우터 등록
app.include_router(diary.router, prefix="/api/v1", tags=["diary"])

@app.get("/")
async def root():
    return {"message": "AI Emotion Diary API", "version": "1.0.0"}

@app.get("/health")
async def health_check():
    return {"status": "healthy"}




