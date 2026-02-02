"""
SeasonalAI Configuration
"""
import os
from dotenv import load_dotenv
from pathlib import Path

load_dotenv()

# Paths
BASE_DIR = Path(__file__).parent
OUTPUT_DIR = BASE_DIR / "output"
TEMPLATES_DIR = BASE_DIR / "templates"

# API Keys
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")
TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN", "")
TELEGRAM_CHAT_ID = os.getenv("TELEGRAM_CHAT_ID", "")

# Server
API_HOST = os.getenv("API_HOST", "0.0.0.0")
API_PORT = int(os.getenv("API_PORT", "8000"))

# Content Settings
CONTENT_SETTINGS = {
    "food_count": 3,           # 추천 제철 음식 수
    "travel_count": 2,         # 추천 여행지 수
    "fashion_count": 3,        # 패션 아이템 수
    "hashtag_count": 15,       # 해시태그 수
    "language": "ko",          # 출력 언어
}

# OpenAI Settings
OPENAI_MODEL = "gpt-4o-mini"
OPENAI_MAX_TOKENS = 2000
