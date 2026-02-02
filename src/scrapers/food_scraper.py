"""
음식 정보 스크래퍼 - 추가 레시피 정보 수집
"""
import httpx
from bs4 import BeautifulSoup
from typing import Dict, List, Any, Optional
import asyncio


class FoodScraper:
    """음식/레시피 정보 스크래퍼"""
    
    def __init__(self):
        self.headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
        }
    
    async def search_recipe(self, food_name: str) -> Optional[Dict[str, Any]]:
        """
        음식 이름으로 레시피 검색 (만개의레시피 등)
        
        Args:
            food_name: 음식 이름
            
        Returns:
            레시피 정보 딕셔너리
        """
        try:
            async with httpx.AsyncClient() as client:
                # 만개의레시피 검색
                url = f"https://www.10000recipe.com/recipe/list.html?q={food_name}"
                response = await client.get(url, headers=self.headers, timeout=10.0)
                
                if response.status_code == 200:
                    soup = BeautifulSoup(response.text, 'lxml')
                    
                    # 레시피 리스트에서 첫 번째 결과
                    recipe_item = soup.select_one('.common_sp_list_li')
                    
                    if recipe_item:
                        title_elem = recipe_item.select_one('.common_sp_caption_tit')
                        desc_elem = recipe_item.select_one('.common_sp_caption_rv')
                        
                        return {
                            "title": title_elem.text.strip() if title_elem else food_name,
                            "description": desc_elem.text.strip() if desc_elem else "",
                            "source": "만개의레시피",
                            "search_url": url
                        }
        except Exception as e:
            print(f"레시피 검색 오류 ({food_name}): {e}")
        
        return None
    
    def get_simple_recipe_tips(self, food_name: str) -> List[str]:
        """
        음식별 간단한 조리 팁 반환 (정적 데이터)
        
        Args:
            food_name: 음식 이름
            
        Returns:
            조리 팁 리스트
        """
        tips_data = {
            "굴": [
                "신선한 굴은 우유에 살짝 담가 씻으면 비린내 제거",
                "굴전은 튀김옷을 얇게 입혀야 바삭",
                "생굴은 레몬즙과 함께 먹으면 궁합이 좋음",
            ],
            "딸기": [
                "꼭지를 먼저 떼지 말고 세척 후 바로 먹기",
                "설탕에 재우면 과즙이 더 풍부해짐",
                "냉동 보관 시 설탕 뿌려서 밀봉",
            ],
            "주꾸미": [
                "밀가루로 주물러 씻으면 점액 제거",
                "내장의 알이 가장 맛있는 부분",
                "고추장 양념에 볶으면 봄철 별미",
            ],
            "미나리": [
                "줄기가 너무 굵지 않은 것이 연함",
                "끓는 물에 살짝 데쳐 아삭함 유지",
                "초고추장에 무쳐 먹으면 최고",
            ],
            "수박": [
                "두드렸을 때 맑은 소리가 나야 잘 익은 것",
                "껍질이 짙은 녹색에 줄무늬가 선명한 것",
                "씨 주변이 가장 달콤함",
            ],
            "고등어": [
                "배가 단단하고 눈이 맑은 것이 신선",
                "굵은 소금 뿌려 30분 절이면 비린내 제거",
                "무와 함께 조리면 맛이 깔끔",
            ],
            "사과": [
                "꼭지 주변이 노랗게 변하면 잘 익은 것",
                "소금물에 담그면 갈변 방지",
                "냉장 보관 시 비닐에 싸서 수분 유지",
            ],
            "귤": [
                "껍질이 얇고 들었을 때 무거운 것이 달콤",
                "상온 보관이 더 맛있음",
                "껍질은 말려서 차로 활용 가능",
            ],
        }
        
        return tips_data.get(food_name, [
            f"{food_name}은(는) 제철에 먹어야 가장 맛있어요",
            "신선한 재료 선택이 가장 중요해요",
            "간단한 양념으로 재료 본연의 맛을 살려보세요",
        ])


if __name__ == "__main__":
    scraper = FoodScraper()
    
    # 동기 테스트
    tips = scraper.get_simple_recipe_tips("딸기")
    print("딸기 조리 팁:")
    for tip in tips:
        print(f"  - {tip}")
