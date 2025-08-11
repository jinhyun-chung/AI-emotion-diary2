# AI 감성 일기장 (AI Emotion Diary)

## 프로젝트 개요

AI 감성 일기장은 사용자가 작성한 일기 내용을 AI(GPT)가 분석하여 감성 상태를 파악하고, 그에 대한 이미지와 감성 그래프를 시각화하는 웹 애플리케이션입니다.

### 주요 기능
- 일기 작성 및 저장
- AI를 통한 감성 분석 (평안, 만족, 행복, 걱정, 불안, 화남, 우울, 피곤 등)
- 감성 상태에 따른 이미지 생성
- 감성 변화 그래프 시각화
- 감성 통계 및 인사이트 제공

## 기술 스택

- **프론트엔드**: Vue.js 3, Vite, Tailwind CSS
- **백엔드**: FastAPI, Python 3.11+
- **AI**: OpenAI GPT API
- **데이터베이스**: SQLite (개발용)

## 프로젝트 구조

```
AI-emotion-diary2/
├── backend/                 # FastAPI 백엔드
│   ├── app/
│   │   ├── __init__.py
│   │   ├── main.py         # FastAPI 애플리케이션 진입점
│   │   ├── models/         # 데이터 모델
│   │   │   ├── __init__.py
│   │   │   └── diary.py
│   │   ├── services/       # 비즈니스 로직
│   │   │   ├── __init__.py
│   │   │   ├── ai_service.py
│   │   │   └── emotion_analyzer.py
│   │   ├── api/           # API 라우터
│   │   │   ├── __init__.py
│   │   │   └── diary.py
│   │   └── utils/         # 유틸리티 함수
│   │       ├── __init__.py
│   │       └── helpers.py
│   ├── requirements.txt   # Python 의존성
│   └── .env.example      # 환경 변수 예시
├── frontend/              # Vue.js 프론트엔드
│   ├── src/
│   │   ├── components/   # Vue 컴포넌트
│   │   │   ├── DiaryEditor.vue
│   │   │   ├── EmotionChart.vue
│   │   │   └── EmotionImage.vue
│   │   ├── views/        # 페이지 뷰
│   │   │   ├── Home.vue
│   │   │   └── Diary.vue
│   │   ├── services/     # API 서비스
│   │   │   └── api.js
│   │   ├── stores/       # Pinia 스토어
│   │   │   └── diary.js
│   │   ├── App.vue
│   │   └── main.js
│   ├── package.json
│   └── vite.config.js
├── .gitignore
└── README.md
```

## 설치 및 실행

### 백엔드 실행

1. Python 가상환경 생성 및 활성화:
```bash
cd backend
python -m venv venv
# Windows
venv\Scripts\activate
# macOS/Linux
source venv/bin/activate
```

2. 의존성 설치:
```bash
pip install -r requirements.txt
```

3. 환경 변수 설정:
```bash
cp env.example .env
# .env 파일을 편집하여 OpenAI API 키 등 설정
```

4. 서버 실행:
```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

백엔드는 `http://localhost:8000`에서 실행됩니다.

### 프론트엔드 실행

1. 의존성 설치:
```bash
cd frontend
npm install
```

2. 개발 서버 실행:
```bash
npm run dev
```

프론트엔드는 `http://localhost:5173`에서 실행됩니다.

## GitHub 협업 가이드

### 초기 설정 (최초 1회만)

1. Git 저장소 초기화:
```bash
git init
git remote add origin https://github.com/jinhyun-chung/AI-감성-일기장
```

2. 첫 번째 커밋 및 푸시:
```bash
git add .
git commit -m "Initial commit: Project structure setup"
git push -u origin main
```

### 일상적인 작업 흐름

#### 작업 시작 시 (새로운 컴퓨터에서)
1. 최신 코드 가져오기:
```bash
git pull origin main
```

2. 백엔드 의존성 설치 (필요시):
```bash
cd backend
pip install -r requirements.txt
```

3. 프론트엔드 의존성 설치 (필요시):
```bash
cd frontend
npm install
```

#### 작업 완료 후 저장하기
1. 변경사항 확인:
```bash
git status
```

2. 변경된 파일들 스테이징:
```bash
git add .
# 또는 특정 파일만: git add 파일명
```

3. 커밋 생성:
```bash
git commit -m "작업 내용을 간단히 설명"
# 예: git commit -m "Add emotion analysis feature"
```

4. GitHub에 푸시:
```bash
git push origin main
```

### 유용한 Git 명령어

- **변경사항 확인**: `git status`
- **변경 이력 확인**: `git log --oneline`
- **특정 파일의 변경사항 확인**: `git diff 파일명`
- **브랜치 생성**: `git checkout -b 브랜치명`
- **브랜치 전환**: `git checkout 브랜치명`
- **브랜치 목록**: `git branch`

### 주의사항

1. **작업 전 항상 pull**: 새로운 컴퓨터에서 작업하기 전에 `git pull`을 실행하여 최신 코드를 가져오세요.
2. **의미있는 커밋 메시지**: 커밋 메시지는 작업 내용을 명확히 설명하도록 작성하세요.
3. **작업 단위로 커밋**: 한 번에 너무 많은 변경사항을 커밋하지 말고, 논리적인 단위로 나누어 커밋하세요.
4. **환경 변수 관리**: `.env` 파일은 `.gitignore`에 포함되어 있으므로, API 키 등 민감한 정보는 안전합니다.

## API 문서

백엔드 서버 실행 후 `http://localhost:8000/docs`에서 Swagger UI를 통해 API 문서를 확인할 수 있습니다.

## 라이선스

MIT License
