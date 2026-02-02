# 🌸 SeasonalAI

> 인스타그래머/블로거를 위한 제철 콘텐츠 자동 생성 서비스

[![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)](https://python.org)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.109-green.svg)](https://fastapi.tiangolo.com)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

## ✨ 주요 기능

1. **🍽️ 제철 음식 콘텐츠** - 이번 달 제철 음식 3가지 + 레시피 + 캡션
2. **✈️ 여행지 추천** - 지금 가볼만한 여행지 + 포토스팟 + 해시태그
3. **👗 시즌 아이템** - 패션/인테리어 트렌드 아이템 추천
4. **📝 바로 쓰는 캡션** - SNS용 캡션 + 해시태그 자동 생성
5. **📦 주간 패키지** - 한 주간 사용할 콘텐츠 올인원 패키지

## 🚀 빠른 시작

### 1. 설치

```bash
# 저장소 클론
git clone https://github.com/yourusername/SeasonalAI.git
cd SeasonalAI

# 가상환경 생성 (권장)
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# 의존성 설치
pip install -r requirements.txt
```

### 2. 환경 설정

```bash
# .env 파일 생성
cp .env.example .env

# .env 파일 편집
OPENAI_API_KEY=sk-your-api-key
TELEGRAM_BOT_TOKEN=your-bot-token
```

### 3. 실행

```bash
# 제철 정보 확인
python main.py info

# 콘텐츠 생성
python main.py generate "겨울 딸기 브런치"

# 주간 패키지 생성
python main.py weekly

# 텔레그램 봇 실행
python main.py bot

# API 서버 실행
python api.py
```

## 📖 사용 방법

### CLI 명령어

```bash
# 현재 달 제철 정보
python main.py info

# 특정 달 제철 정보
python main.py info --month 3

# 콘텐츠 생성
python main.py generate "주제"

# 주간 패키지 (Markdown/HTML 저장)
python main.py weekly
```

### 텔레그램 봇

1. [@BotFather](https://t.me/botfather)에서 봇 생성
2. `.env`에 토큰 설정
3. `python main.py bot` 실행
4. 봇에서 `/start` 입력

**봇 명령어:**
- `/food` - 제철 음식 보기
- `/travel` - 추천 여행지
- `/items` - 시즌 아이템
- `/weekly` - 주간 패키지
- `/post [주제]` - 빠른 포스트 생성

### REST API

```bash
# 서버 실행
python api.py
```

**API 엔드포인트:**

| 메서드 | 경로 | 설명 |
|--------|------|------|
| GET | `/seasonal` | 제철 정보 |
| GET | `/foods` | 제철 음식 |
| GET | `/travel` | 추천 여행지 |
| POST | `/generate/content` | 콘텐츠 생성 |
| POST | `/generate/hashtags` | 해시태그 생성 |
| GET | `/weekly` | 주간 패키지 |

**예시:**
```bash
# 제철 정보 조회
curl http://localhost:8000/seasonal?month=2

# 콘텐츠 생성
curl -X POST http://localhost:8000/generate/content \
  -H "Content-Type: application/json" \
  -d '{"topic": "봄 딸기 브런치"}'
```

## 📁 프로젝트 구조

```
SeasonalAI/
├── src/
│   ├── scrapers/           # 데이터 수집
│   │   ├── seasonal_data.py    # 제철 정보 DB
│   │   ├── food_scraper.py     # 음식 정보
│   │   └── travel_scraper.py   # 여행 정보
│   ├── generators/         # 콘텐츠 생성
│   │   ├── content_generator.py  # AI 콘텐츠
│   │   └── caption_generator.py  # 캡션/해시태그
│   ├── bot/               # 텔레그램 봇
│   │   └── telegram_bot.py
│   └── utils/             # 유틸리티
│       ├── helpers.py
│       └── package_exporter.py
├── output/                # 생성된 콘텐츠
├── templates/             # 템플릿
├── docs/                  # 문서
│   ├── PRD.md
│   └── MVP.md
├── main.py               # CLI 진입점
├── api.py                # FastAPI 서버
├── config.py             # 설정
├── requirements.txt
└── README.md
```

## 🔧 기술 스택

- **언어:** Python 3.10+
- **웹 프레임워크:** FastAPI
- **AI:** OpenAI GPT-4o-mini
- **봇:** python-telegram-bot
- **스크래핑:** httpx, BeautifulSoup4
- **템플릿:** Jinja2

## 📊 제철 데이터

12개월 전체 데이터 포함:
- 월별 제철 음식 5개 (총 60개)
- 월별 추천 여행지 2곳 (총 24곳)
- 월별 시즌 아이템 4개 (총 48개)

## 🤝 기여하기

1. Fork 하기
2. Feature 브랜치 생성 (`git checkout -b feature/amazing`)
3. 커밋 (`git commit -m 'Add amazing feature'`)
4. Push (`git push origin feature/amazing`)
5. Pull Request 생성

## 📄 라이선스

MIT License - 자유롭게 사용하세요!

## 👨‍💻 만든 사람

SeasonalAI Team

---

🌿 **제철 콘텐츠로 SNS를 풍성하게!**
