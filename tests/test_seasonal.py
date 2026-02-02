"""
SeasonalAI 기본 테스트
"""
import pytest
import sys
from pathlib import Path

# 프로젝트 루트를 path에 추가
sys.path.insert(0, str(Path(__file__).parent.parent))

from src.scrapers.seasonal_data import SeasonalDataProvider
from src.generators.caption_generator import CaptionGenerator
from src.utils.helpers import format_date_korean, truncate_text, get_season


class TestSeasonalDataProvider:
    """SeasonalDataProvider 테스트"""
    
    def setup_method(self):
        self.provider = SeasonalDataProvider()
    
    def test_get_seasonal_foods(self):
        """제철 음식 반환 테스트"""
        foods = self.provider.get_seasonal_foods(2)
        
        assert len(foods) > 0
        assert "name" in foods[0]
        assert "category" in foods[0]
    
    def test_get_seasonal_travel(self):
        """여행지 반환 테스트"""
        travel = self.provider.get_seasonal_travel(3)
        
        assert len(travel) > 0
        assert "name" in travel[0]
        assert "spots" in travel[0]
    
    def test_get_seasonal_items(self):
        """시즌 아이템 반환 테스트"""
        items = self.provider.get_seasonal_items(12)
        
        assert len(items) > 0
        assert "name" in items[0]
        assert "category" in items[0]
    
    def test_get_all_seasonal_data(self):
        """전체 데이터 반환 테스트"""
        data = self.provider.get_all_seasonal_data(1)
        
        assert "month" in data
        assert "foods" in data
        assert "travel" in data
        assert "items" in data
        assert data["month"] == 1
    
    def test_all_months_have_data(self):
        """모든 월에 데이터 있는지 테스트"""
        for month in range(1, 13):
            data = self.provider.get_all_seasonal_data(month)
            assert len(data["foods"]) >= 3
            assert len(data["travel"]) >= 1
            assert len(data["items"]) >= 2


class TestCaptionGenerator:
    """CaptionGenerator 테스트"""
    
    def setup_method(self):
        self.generator = CaptionGenerator()
    
    def test_generate_hashtags(self):
        """해시태그 생성 테스트"""
        hashtags = self.generator.generate_hashtags("food", count=10)
        
        assert len(hashtags) <= 10
        assert all(tag.startswith("#") for tag in hashtags)
    
    def test_generate_hashtags_with_keywords(self):
        """키워드 포함 해시태그 테스트"""
        hashtags = self.generator.generate_hashtags(
            "food",
            keywords=["딸기", "브런치"],
            count=15
        )
        
        assert "#딸기" in hashtags or any("딸기" in tag for tag in hashtags)
    
    def test_generate_caption(self):
        """캡션 생성 테스트"""
        caption = self.generator.generate_caption(
            category="food",
            subject="딸기",
            description="맛있는 딸기입니다"
        )
        
        assert "딸기" in caption
        assert len(caption) > 0
    
    def test_generate_full_post(self):
        """전체 포스트 생성 테스트"""
        post = self.generator.generate_full_post(
            category="travel",
            subject="부산",
            description="바다가 예쁜 도시"
        )
        
        assert "caption" in post
        assert "hashtags" in post
        assert "full_post" in post
        assert "부산" in post["full_post"]


class TestHelpers:
    """유틸리티 함수 테스트"""
    
    def test_format_date_korean(self):
        """한국어 날짜 포맷 테스트"""
        from datetime import datetime
        
        date = datetime(2024, 2, 15)
        result = format_date_korean(date)
        
        assert "2024년" in result
        assert "2월" in result
        assert "15일" in result
    
    def test_truncate_text_short(self):
        """짧은 텍스트 자르기 테스트"""
        text = "짧은 텍스트"
        result = truncate_text(text, 50)
        
        assert result == text
    
    def test_truncate_text_long(self):
        """긴 텍스트 자르기 테스트"""
        text = "이것은 매우 긴 텍스트입니다. " * 10
        result = truncate_text(text, 30)
        
        assert len(result) <= 33  # 30 + "..."
        assert result.endswith("...")
    
    def test_get_season(self):
        """계절 반환 테스트"""
        assert get_season(1) == "겨울"
        assert get_season(4) == "봄"
        assert get_season(7) == "여름"
        assert get_season(10) == "가을"


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
