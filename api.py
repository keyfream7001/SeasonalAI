"""
SeasonalAI FastAPI 서버
"""
from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse, HTMLResponse
from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime

from src.scrapers.seasonal_data import SeasonalDataProvider
from src.generators.content_generator import ContentGenerator, MockContentGenerator
from src.generators.caption_generator import CaptionGenerator
from src.utils.package_exporter import PackageExporter
import config

# FastAPI 앱 생성
app = FastAPI(
    title="SeasonalAI API",
    description="제철 콘텐츠 자동 생성 API",
    version="0.1.0",
)

# CORS 설정
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 의존성 초기화
seasonal_data = SeasonalDataProvider()
caption_generator = CaptionGenerator()

# 콘텐츠 생성기 (API 키에 따라 선택)
if config.OPENAI_API_KEY:
    content_generator = ContentGenerator(config.OPENAI_API_KEY)
else:
    content_generator = MockContentGenerator()


# Pydantic 모델
class ContentRequest(BaseModel):
    topic: str
    style: str = "인스타그램"


class HashtagRequest(BaseModel):
    category: str
    keywords: Optional[List[str]] = None
    count: int = 15


# API 엔드포인트
@app.get("/")
async def root():
    """API 루트"""
    return {
        "service": "SeasonalAI",
        "version": "0.1.0",
        "description": "제철 콘텐츠 자동 생성 API",
        "endpoints": {
            "/seasonal": "제철 정보 조회",
            "/foods": "제철 음식 목록",
            "/travel": "추천 여행지",
            "/items": "시즌 아이템",
            "/generate/content": "콘텐츠 생성",
            "/generate/hashtags": "해시태그 생성",
            "/weekly": "주간 패키지",
        }
    }


@app.get("/seasonal")
async def get_seasonal_info(month: Optional[int] = Query(None, ge=1, le=12)):
    """
    제철 정보 조회
    
    - month: 월 (1-12, 기본값: 현재 월)
    """
    data = seasonal_data.get_all_seasonal_data(month)
    return data


@app.get("/foods")
async def get_seasonal_foods(
    month: Optional[int] = Query(None, ge=1, le=12),
    limit: int = Query(5, ge=1, le=10)
):
    """
    제철 음식 목록
    
    - month: 월 (1-12)
    - limit: 반환할 개수
    """
    foods = seasonal_data.get_seasonal_foods(month)
    return {"month": month or datetime.now().month, "foods": foods[:limit]}


@app.get("/travel")
async def get_seasonal_travel(month: Optional[int] = Query(None, ge=1, le=12)):
    """
    추천 여행지
    
    - month: 월 (1-12)
    """
    travel = seasonal_data.get_seasonal_travel(month)
    return {"month": month or datetime.now().month, "destinations": travel}


@app.get("/items")
async def get_seasonal_items(
    month: Optional[int] = Query(None, ge=1, le=12),
    category: Optional[str] = Query(None, description="패션 또는 인테리어")
):
    """
    시즌 아이템
    
    - month: 월 (1-12)
    - category: 필터 (패션/인테리어)
    """
    items = seasonal_data.get_seasonal_items(month)
    
    if category:
        items = [i for i in items if i['category'] == category]
    
    return {"month": month or datetime.now().month, "items": items}


@app.post("/generate/content")
async def generate_content(request: ContentRequest):
    """
    콘텐츠 생성
    
    요청 본문:
    - topic: 주제 (예: "겨울 딸기 브런치")
    - style: 스타일 (기본값: 인스타그램)
    """
    try:
        content = content_generator.generate_quick_post(request.topic, request.style)
        return {
            "topic": request.topic,
            "style": request.style,
            "content": content,
            "generated_at": datetime.now().isoformat(),
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/generate/hashtags")
async def generate_hashtags(request: HashtagRequest):
    """
    해시태그 생성
    
    요청 본문:
    - category: 카테고리 (food/travel/fashion/interior)
    - keywords: 추가 키워드 (선택)
    - count: 개수 (기본값: 15)
    """
    hashtags = caption_generator.generate_hashtags(
        category=request.category,
        keywords=request.keywords,
        count=request.count,
    )
    return {
        "category": request.category,
        "hashtags": hashtags,
        "count": len(hashtags),
    }


@app.get("/generate/food/{food_name}")
async def generate_food_content(food_name: str):
    """
    특정 음식 콘텐츠 생성
    
    - food_name: 음식 이름 (예: 딸기)
    """
    # 음식 데이터 찾기
    foods = seasonal_data.get_seasonal_foods()
    food = next((f for f in foods if f['name'] == food_name), None)
    
    if not food:
        # 직접 생성
        food = {
            "name": food_name,
            "category": "음식",
            "keywords": [food_name],
            "benefits": "제철 음식",
        }
    
    content = content_generator.generate_food_content(food)
    return content


@app.get("/generate/travel/{destination}")
async def generate_travel_content(destination: str):
    """
    특정 여행지 콘텐츠 생성
    
    - destination: 여행지 이름 (예: 부산)
    """
    # 여행지 데이터 찾기
    travels = seasonal_data.get_seasonal_travel()
    dest = next((t for t in travels if t['name'] == destination), None)
    
    if not dest:
        dest = {
            "name": destination,
            "theme": "여행",
            "spots": [destination],
            "hashtags": [f"{destination}여행"],
        }
    
    content = content_generator.generate_travel_content(dest)
    return content


@app.get("/weekly")
async def get_weekly_package(
    month: Optional[int] = Query(None, ge=1, le=12),
    export: bool = Query(False, description="파일로 저장 여부")
):
    """
    주간 콘텐츠 패키지 생성
    
    - month: 월 (1-12)
    - export: 파일 저장 여부
    
    ⚠️ 이 엔드포인트는 시간이 걸릴 수 있습니다 (1-2분)
    """
    try:
        package = content_generator.generate_weekly_package(month)
        
        result = {
            "month": package['month'],
            "month_name": package['month_name'],
            "generated_at": package['generated_at'],
            "food_count": len(package['food_contents']),
            "travel_count": len(package['travel_contents']),
            "package": package,
        }
        
        if export:
            exporter = PackageExporter()
            md_path = exporter.export_to_markdown(package)
            html_path = exporter.export_to_html(package)
            result["files"] = {
                "markdown": str(md_path),
                "html": str(html_path),
            }
        
        return result
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/health")
async def health_check():
    """헬스체크"""
    return {
        "status": "healthy",
        "timestamp": datetime.now().isoformat(),
        "openai_configured": bool(config.OPENAI_API_KEY),
    }


# 서버 실행
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "api:app",
        host=config.API_HOST,
        port=config.API_PORT,
        reload=True,
    )
