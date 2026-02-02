"""
콘텐츠 생성 엔진 - OpenAI API를 활용한 콘텐츠 자동 생성
"""
import os
from typing import Dict, List, Any, Optional
from openai import OpenAI
from datetime import datetime

from ..scrapers.seasonal_data import SeasonalDataProvider
from ..scrapers.food_scraper import FoodScraper
from ..scrapers.travel_scraper import TravelScraper


class ContentGenerator:
    """OpenAI 기반 콘텐츠 생성기"""
    
    def __init__(self, api_key: str = None):
        self.api_key = api_key or os.getenv("OPENAI_API_KEY")
        self.client = OpenAI(api_key=self.api_key) if self.api_key else None
        self.model = "gpt-4o-mini"
        
        # 데이터 제공자들
        self.seasonal_data = SeasonalDataProvider()
        self.food_scraper = FoodScraper()
        self.travel_scraper = TravelScraper()
    
    def _call_openai(self, prompt: str, system_prompt: str = None) -> str:
        """OpenAI API 호출"""
        if not self.client:
            return "[OpenAI API 키가 설정되지 않았습니다]"
        
        messages = []
        if system_prompt:
            messages.append({"role": "system", "content": system_prompt})
        messages.append({"role": "user", "content": prompt})
        
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                max_tokens=2000,
                temperature=0.7,
            )
            return response.choices[0].message.content
        except Exception as e:
            return f"[API 오류: {str(e)}]"
    
    def generate_food_content(self, food: Dict[str, Any]) -> Dict[str, Any]:
        """
        제철 음식 콘텐츠 생성
        
        Args:
            food: 음식 정보 딕셔너리
            
        Returns:
            생성된 콘텐츠 (레시피, 캡션, 해시태그 포함)
        """
        system_prompt = """당신은 한국의 음식 전문 인플루언서입니다.
인스타그램과 블로그에 올릴 수 있는 매력적인 콘텐츠를 작성합니다.
톤앤매너: 친근하고 따뜻하며, 제철 음식의 매력을 잘 전달합니다."""
        
        prompt = f"""다음 제철 음식에 대한 인스타그램 콘텐츠를 작성해주세요:

음식: {food['name']}
카테고리: {food['category']}
관련 키워드: {', '.join(food['keywords'])}
건강 효과: {food['benefits']}

다음 형식으로 작성해주세요:
1. 간단한 소개 (2-3문장)
2. 간단 레시피 (재료 + 조리법 5단계 이내)
3. 먹방 캡션 (인스타그램용, 이모지 포함)
4. 해시태그 10개 (# 포함)"""
        
        content = self._call_openai(prompt, system_prompt)
        tips = self.food_scraper.get_simple_recipe_tips(food['name'])
        
        return {
            "food": food,
            "generated_content": content,
            "tips": tips,
        }
    
    def generate_travel_content(self, destination: Dict[str, Any]) -> Dict[str, Any]:
        """
        여행지 콘텐츠 생성
        
        Args:
            destination: 여행지 정보 딕셔너리
            
        Returns:
            생성된 콘텐츠 (여행 가이드, 캡션, 해시태그 포함)
        """
        system_prompt = """당신은 한국 여행 전문 인플루언서입니다.
인스타그램과 블로그에 올릴 수 있는 매력적인 여행 콘텐츠를 작성합니다.
톤앤매너: 설레고 즐거운 분위기, 실용적인 정보 제공."""
        
        photo_spots = self.travel_scraper.get_photo_spots(destination['name'])
        travel_tips = self.travel_scraper.get_travel_tips(destination['name'])
        
        prompt = f"""다음 여행지에 대한 인스타그램 콘텐츠를 작성해주세요:

여행지: {destination['name']}
테마: {destination['theme']}
추천 스팟: {', '.join(destination['spots'])}

다음 형식으로 작성해주세요:
1. 여행지 소개 (왜 지금 가야 하는지, 2-3문장)
2. 하루 추천 코스 (3-4곳)
3. 인스타그램 캡션 (감성적, 이모지 포함)
4. 해시태그 10개 (# 포함)"""
        
        content = self._call_openai(prompt, system_prompt)
        
        return {
            "destination": destination,
            "generated_content": content,
            "photo_spots": photo_spots,
            "tips": travel_tips,
        }
    
    def generate_item_content(self, items: List[Dict[str, Any]]) -> Dict[str, Any]:
        """
        시즌 아이템 콘텐츠 생성
        
        Args:
            items: 아이템 정보 리스트
            
        Returns:
            생성된 콘텐츠
        """
        system_prompt = """당신은 패션/인테리어 전문 인플루언서입니다.
시즌에 맞는 스타일링 팁과 아이템 추천 콘텐츠를 작성합니다.
톤앤매너: 세련되고 트렌디하며, 실용적인 조언 제공."""
        
        fashion_items = [i for i in items if i['category'] == '패션']
        interior_items = [i for i in items if i['category'] == '인테리어']
        
        prompt = f"""다음 시즌 아이템들에 대한 스타일링 콘텐츠를 작성해주세요:

패션 아이템: {', '.join([f"{i['name']}({i['style']})" for i in fashion_items])}
인테리어 아이템: {', '.join([f"{i['name']}({i['style']})" for i in interior_items])}

다음 형식으로 작성해주세요:
1. 이번 시즌 트렌드 키워드 (3개)
2. 패션 스타일링 팁 (어떻게 입을지)
3. 인테리어 연출 팁 (어떻게 배치할지)
4. 인스타그램 캡션 (이모지 포함)
5. 해시태그 10개"""
        
        content = self._call_openai(prompt, system_prompt)
        
        return {
            "items": items,
            "generated_content": content,
        }
    
    def generate_weekly_package(self, month: int = None) -> Dict[str, Any]:
        """
        주간 콘텐츠 패키지 생성
        
        Args:
            month: 월 (기본값: 현재 월)
            
        Returns:
            주간 콘텐츠 패키지
        """
        data = self.seasonal_data.get_all_seasonal_data(month)
        
        # 음식 콘텐츠 (상위 3개)
        food_contents = []
        for food in data['foods'][:3]:
            food_contents.append(self.generate_food_content(food))
        
        # 여행 콘텐츠 (상위 2개)
        travel_contents = []
        for dest in data['travel'][:2]:
            travel_contents.append(self.generate_travel_content(dest))
        
        # 아이템 콘텐츠
        item_content = self.generate_item_content(data['items'])
        
        return {
            "month": data['month'],
            "month_name": data['month_name'],
            "generated_at": datetime.now().isoformat(),
            "food_contents": food_contents,
            "travel_contents": travel_contents,
            "item_content": item_content,
        }
    
    def generate_quick_post(self, topic: str, style: str = "인스타그램") -> str:
        """
        빠른 포스트 생성
        
        Args:
            topic: 주제
            style: 스타일 (인스타그램, 블로그, 트위터)
            
        Returns:
            생성된 포스트
        """
        system_prompt = f"""당신은 {style} 전문 콘텐츠 크리에이터입니다.
주어진 주제에 대해 바로 올릴 수 있는 포스트를 작성합니다."""
        
        prompt = f"""'{topic}'에 대한 {style} 포스트를 작성해주세요.

포함 요소:
- 매력적인 첫 문장 (훅)
- 본문 (정보 + 감성)
- 마무리 (행동 유도)
- 이모지 적절히 사용
- 해시태그 5-10개"""
        
        return self._call_openai(prompt, system_prompt)


# 테스트용 Mock 생성기 (API 키 없을 때 사용)
class MockContentGenerator(ContentGenerator):
    """테스트용 Mock 콘텐츠 생성기"""
    
    def _call_openai(self, prompt: str, system_prompt: str = None) -> str:
        """Mock 응답 반환"""
        return """📝 **제철 음식 콘텐츠 예시**

🍓 딸기의 계절이 돌아왔어요!
새콤달콤한 겨울 딸기는 비타민C가 풍부해서 
피부 건강에도 좋답니다.

**간단 레시피: 딸기 요거트볼**
1. 그릭요거트 한 컵 준비
2. 신선한 딸기 5-6개 썰기
3. 그래놀라 한 줌 올리기
4. 꿀 살짝 뿌리기
5. 민트잎으로 마무리 🌿

맛있게 드시고 행복한 하루 되세요! 💕

#딸기 #제철과일 #딸기맛집 #딸기스타그램 
#요거트볼 #브런치 #홈카페 #먹스타그램
#겨울딸기 #비타민C"""


if __name__ == "__main__":
    # 테스트
    generator = MockContentGenerator()
    
    test_food = {
        "name": "딸기",
        "category": "과일", 
        "keywords": ["설향딸기", "겨울딸기"],
        "benefits": "비타민C, 안토시아닌"
    }
    
    result = generator.generate_food_content(test_food)
    print(result["generated_content"])
