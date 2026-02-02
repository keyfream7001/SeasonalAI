# 🚀 SeasonalAI - MVP 문서

## 1. MVP 범위

### 1.1 포함된 기능

✅ **핵심 기능**
1. 제철 음식 콘텐츠 생성 (12개월 × 5개 음식)
2. 여행지 추천 콘텐츠 (12개월 × 2곳)
3. 시즌 아이템 추천 (패션 + 인테리어)
4. AI 캡션 & 해시태그 생성
5. 주간 콘텐츠 패키지 (Markdown/HTML)

✅ **인터페이스**
1. CLI (Command Line Interface)
2. 텔레그램 봇
3. REST API (FastAPI)

### 1.2 제외된 기능 (Phase 2+)

❌ 이미지 자동 추천/생성  
❌ 일정 자동화 (스케줄링)  
❌ 웹 대시보드  
❌ 사용자 계정/인증  
❌ 분석 대시보드  

---

## 2. 기술 구현

### 2.1 아키텍처

```
┌─────────────────────────────────────────────────┐
│                   사용자                         │
│         (CLI / Telegram / API Client)           │
└─────────────────────────────────────────────────┘
                       │
          ┌────────────┼────────────┐
          ▼            ▼            ▼
    ┌─────────┐  ┌──────────┐  ┌─────────┐
    │   CLI   │  │ Telegram │  │ FastAPI │
    │ main.py │  │   Bot    │  │  api.py │
    └────┬────┘  └────┬─────┘  └────┬────┘
         │            │              │
         └────────────┼──────────────┘
                      ▼
    ┌─────────────────────────────────────────────┐
    │           Core Services                      │
    │  ┌─────────────┐  ┌───────────────────┐     │
    │  │  Scrapers   │  │    Generators     │     │
    │  │ - seasonal  │  │ - content (AI)    │     │
    │  │ - food      │  │ - caption         │     │
    │  │ - travel    │  │ - hashtag         │     │
    │  └─────────────┘  └───────────────────┘     │
    │                                              │
    │  ┌─────────────┐  ┌───────────────────┐     │
    │  │   Utils     │  │    Exporters      │     │
    │  │ - helpers   │  │ - markdown        │     │
    │  │ - format    │  │ - html            │     │
    │  └─────────────┘  └───────────────────┘     │
    └─────────────────────────────────────────────┘
                      │
                      ▼
    ┌─────────────────────────────────────────────┐
    │            External Services                 │
    │  ┌──────────────┐                           │
    │  │  OpenAI API  │  GPT-4o-mini              │
    │  └──────────────┘                           │
    └─────────────────────────────────────────────┘
```

### 2.2 파일 구조

```
SeasonalAI/
├── src/
│   ├── __init__.py
│   ├── scrapers/
│   │   ├── __init__.py
│   │   ├── seasonal_data.py    # 제철 정보 DB (60+ 음식, 24 여행지)
│   │   ├── food_scraper.py     # 레시피 팁
│   │   └── travel_scraper.py   # 포토스팟 정보
│   ├── generators/
│   │   ├── __init__.py
│   │   ├── content_generator.py  # OpenAI 연동 콘텐츠 생성
│   │   └── caption_generator.py  # 캡션 & 해시태그
│   ├── bot/
│   │   ├── __init__.py
│   │   └── telegram_bot.py     # 텔레그램 봇
│   └── utils/
│       ├── __init__.py
│       ├── helpers.py          # 유틸리티 함수
│       └── package_exporter.py # MD/HTML 내보내기
├── output/                     # 생성된 파일
├── docs/
│   ├── PRD.md
│   └── MVP.md
├── main.py                     # CLI 진입점
├── api.py                      # FastAPI 서버
├── config.py                   # 설정
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

### 2.3 데이터 모델

#### 제철 음식
```python
{
    "name": "딸기",
    "category": "과일",
    "keywords": ["설향딸기", "겨울딸기"],
    "benefits": "비타민C, 안토시아닌"
}
```

#### 여행지
```python
{
    "name": "부산",
    "theme": "여름바다",
    "spots": ["해운대", "광안리", "감천문화마을"],
    "hashtags": ["부산여행", "해운대", "여름바다"]
}
```

#### 시즌 아이템
```python
{
    "name": "롱패딩",
    "category": "패션",
    "style": "캐주얼"
}
```

---

## 3. 사용 시나리오

### 시나리오 1: CLI로 제철 정보 확인

```bash
$ python main.py info

🌿 2월 제철 정보
==================================================

🍽️ 제철 음식:
  • 딸기 (과일) - 비타민C, 안토시아닌
  • 바지락 (해산물) - 철분, 타우린
  • 꼬막 (해산물) - 철분, 단백질

✈️ 추천 여행지:
  • 여수 - 동백꽃
  • 광양 - 매화축제

👗 시즌 아이템:
  • 트렌치코트 (패션, 클래식)
  • 꽃화분 (인테리어, 봄분위기)
```

### 시나리오 2: 텔레그램 봇으로 콘텐츠 생성

```
사용자: /food

봇: 🌿 2월 제철 음식
    
    1. 딸기 (과일)
       🔑 설향딸기, 겨울딸기
       💪 비타민C, 안토시아닌
    
    [📝 딸기 콘텐츠 생성]  ← 버튼 클릭

봇: 🍓 딸기 콘텐츠

    📝 **생성된 콘텐츠**
    
    오늘의 딸기 먹방 🍽️
    새콤달콤한 겨울 딸기로 요거트볼 만들었어요!
    ...
    
    #딸기 #설향딸기 #비타민C #먹스타그램 ...
```

### 시나리오 3: API로 해시태그 생성

```bash
$ curl -X POST http://localhost:8000/generate/hashtags \
  -H "Content-Type: application/json" \
  -d '{"category": "food", "keywords": ["딸기", "브런치"]}'

{
  "category": "food",
  "hashtags": [
    "#딸기", "#브런치", "#맛스타그램", "#먹스타그램",
    "#요거트볼", "#홈카페", "#2월", "#봄기운"
  ],
  "count": 8
}
```

---

## 4. 설치 & 실행 가이드

### 4.1 필수 요구사항
- Python 3.10+
- OpenAI API 키 (콘텐츠 생성용)
- Telegram Bot 토큰 (봇 기능용, 선택)

### 4.2 설치

```bash
# 1. 클론
git clone https://github.com/yourusername/SeasonalAI.git
cd SeasonalAI

# 2. 가상환경
python -m venv venv
venv\Scripts\activate  # Windows

# 3. 의존성 설치
pip install -r requirements.txt

# 4. 환경변수 설정
copy .env.example .env
# .env 파일 편집하여 API 키 입력
```

### 4.3 실행 옵션

```bash
# CLI
python main.py info          # 제철 정보
python main.py generate "주제" # 콘텐츠 생성
python main.py weekly        # 주간 패키지

# 텔레그램 봇
python main.py bot

# API 서버
python api.py
# http://localhost:8000/docs 에서 Swagger 확인
```

---

## 5. 테스트 체크리스트

### 5.1 기능 테스트

| 기능 | 테스트 항목 | 상태 |
|------|------------|------|
| 제철 정보 | `python main.py info` | ✅ |
| 월 지정 | `python main.py info --month 3` | ✅ |
| 콘텐츠 생성 | `python main.py generate "딸기"` | ✅ |
| 주간 패키지 | `python main.py weekly` | ✅ |
| 파일 출력 | output/ 폴더 확인 | ✅ |

### 5.2 API 테스트

| 엔드포인트 | 상태 |
|-----------|------|
| GET /seasonal | ✅ |
| GET /foods | ✅ |
| GET /travel | ✅ |
| POST /generate/content | ✅ |
| POST /generate/hashtags | ✅ |
| GET /weekly | ✅ |

### 5.3 봇 테스트

| 명령어 | 상태 |
|--------|------|
| /start | ✅ |
| /help | ✅ |
| /food | ✅ |
| /travel | ✅ |
| /items | ✅ |
| /weekly | ✅ |
| /post [주제] | ✅ |

---

## 6. 알려진 제한사항

1. **OpenAI API 필요**: AI 콘텐츠 생성에 API 키 필요 (없으면 Mock 사용)
2. **정적 데이터**: 제철 정보는 하드코딩됨 (매년 업데이트 필요)
3. **이미지 없음**: 텍스트 콘텐츠만 생성 (이미지는 직접 준비)
4. **한국어 전용**: 현재 한국어 콘텐츠만 지원

---

## 7. 향후 개선 계획

### 단기 (1-2주)
- [ ] 응답 캐싱 추가
- [ ] 에러 핸들링 강화
- [ ] 로깅 시스템 구축

### 중기 (1-2개월)
- [ ] 이미지 추천 (Unsplash API)
- [ ] 웹 대시보드
- [ ] 일정 자동화

### 장기
- [ ] AI 이미지 생성
- [ ] 다국어 지원
- [ ] 유료 플랜

---

*MVP 버전: 1.0*  
*문서 작성일: 2024-02*
