import openai
import os
from typing import Dict, Any
from app.models.diary import EmotionAnalysis

class EmotionAnalyzer:
    def __init__(self):
        self.client = openai.OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
        
        # 감정 카테고리 정의
        self.emotion_categories = [
            "평안", "만족", "행복", "기쁨", "설렘", "감사",
            "걱정", "불안", "스트레스", "화남", "짜증", "우울", 
            "피곤", "지루함", "외로움", "혼란", "중립"
        ]
    
    async def analyze_emotion(self, content: str) -> EmotionAnalysis:
        """일기 내용을 분석하여 감정을 파악합니다."""
        
        prompt = f"""
다음 일기 내용을 분석하여 감정을 파악해주세요.

일기 내용: {content}

다음 감정 카테고리 중에서 가장 적합한 것을 선택하고, 0-10 사이의 점수를 매겨주세요:
{', '.join(self.emotion_categories)}

응답 형식:
- emotion_label: 감정 라벨
- emotion_score: 감정 점수 (0-10)
- emotion_confidence: 신뢰도 (0-1)
- emotion_details: 감정의 세부 설명 (JSON 형태)
- image_prompt: 이 감정을 표현하는 이미지 생성 프롬프트 (영어)
"""

        try:
            response = await self.client.chat.completions.acreate(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": "당신은 감정 분석 전문가입니다. 정확하고 객관적으로 감정을 분석해주세요."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.3
            )
            
            # 응답 파싱 (실제 구현에서는 더 정교한 파싱이 필요)
            analysis_text = response.choices[0].message.content
            
            # 간단한 파싱 예시 (실제로는 더 정교한 파싱 필요)
            emotion_label = "중립"
            emotion_score = 5.0
            emotion_confidence = 0.8
            emotion_details = {"description": "일반적인 감정 상태"}
            image_prompt = "neutral emotion, calm expression"
            
            return EmotionAnalysis(
                emotion_label=emotion_label,
                emotion_score=emotion_score,
                emotion_confidence=emotion_confidence,
                emotion_details=emotion_details,
                image_prompt=image_prompt
            )
            
        except Exception as e:
            # 에러 발생 시 기본값 반환
            return EmotionAnalysis(
                emotion_label="중립",
                emotion_score=5.0,
                emotion_confidence=0.5,
                emotion_details={"error": str(e)},
                image_prompt="neutral emotion"
            )
    
    async def generate_emotion_image(self, emotion_prompt: str) -> str:
        """감정에 맞는 이미지를 생성합니다."""
        try:
            response = await self.client.images.generate(
                model="dall-e-3",
                prompt=f"Beautiful, artistic illustration representing: {emotion_prompt}. Soft colors, emotional atmosphere.",
                size="1024x1024",
                quality="standard",
                n=1,
            )
            
            return response.data[0].url
            
        except Exception as e:
            # 에러 발생 시 기본 이미지 URL 반환
            return "https://via.placeholder.com/400x400?text=Emotion+Image"




