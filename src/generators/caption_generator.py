"""
캡션 및 해시태그 생성기
"""
from typing import List, Dict, Any
from datetime import datetime
import random


class CaptionGenerator:
    """SNS 캡션 및 해시태그 생성기"""
    
    def __init__(self):
        # 기본 해시태그 템플릿
        self.base_hashtags = {
            "food": [
                "#맛스타그램", "#먹스타그램", "#음식스타그램", "#푸드스타그램",
                "#오늘뭐먹지", "#맛있겠다", "#혼밥", "#집밥", "#요리스타그램",
                "#제철음식", "#건강식", "#홈쿡", "#레시피", "#쿡스타그램",
            ],
            "travel": [
                "#여행스타그램", "#국내여행", "#여행에미치다", "#나홀로여행",
                "#힐링여행", "#주말여행", "#당일치기", "#포토스팟", "#인생샷",
                "#여행기록", "#여행일기", "#트래블그램", "#여행가고싶다",
            ],
            "fashion": [
                "#오오티디", "#ootd", "#데일리룩", "#패션스타그램",
                "#코디", "#스타일", "#룩북", "#패피", "#인스타패션",
            ],
            "interior": [
                "#인테리어", "#홈스타그램", "#집꾸미기", "#홈데코",
                "#오늘의집", "#인테리어스타그램", "#리빙", "#홈인테리어",
            ],
            "general": [
                "#일상", "#데일리", "#소통해요", "#맞팔", "#선팔", 
                "#인스타그램", "#인스타", "#좋아요", "#팔로우",
            ],
        }
        
        # 시즌별 해시태그
        self.seasonal_hashtags = {
            1: ["#겨울", "#1월", "#새해", "#신년"],
            2: ["#2월", "#겨울끝", "#봄기운", "#설날"],
            3: ["#3월", "#봄", "#벚꽃", "#봄나들이"],
            4: ["#4월", "#봄꽃", "#벚꽃엔딩", "#봄향기"],
            5: ["#5월", "#가정의달", "#초여름", "#석가탄신일"],
            6: ["#6월", "#여름시작", "#장마", "#초여름"],
            7: ["#7월", "#여름휴가", "#바캉스", "#피서"],
            8: ["#8월", "#한여름", "#여름끝", "#휴가"],
            9: ["#9월", "#가을", "#추석", "#단풍시작"],
            10: ["#10월", "#가을여행", "#단풍", "#할로윈"],
            11: ["#11월", "#늦가을", "#겨울준비", "#가을끝"],
            12: ["#12월", "#겨울", "#크리스마스", "#연말"],
        }
        
        # 캡션 템플릿
        self.caption_templates = {
            "food": [
                "오늘의 {food} 먹방 🍽️\n{description}\n\n맛있게 먹고 행복한 하루 💕",
                "{food}의 계절이 돌아왔어요! 🌟\n{description}\n\n여러분도 드셔보세요 😋",
                "제철 {food} 완전 맛있어요 ✨\n{description}\n\n추천합니다! 👍",
            ],
            "travel": [
                "여기가 바로 {destination}! 📍\n{description}\n\n다음엔 어디로 갈까요? 🗺️",
                "{destination}에서 힐링 중 🌿\n{description}\n\n여행은 언제나 옳다 ✈️",
                "드디어 {destination} 도착! 🎉\n{description}\n\n인생샷 건졌어요 📸",
            ],
            "item": [
                "요즘 빠진 {item} 💖\n{description}\n\n강추해요!",
                "이번 시즌 머스트해브 {item} ✨\n{description}\n\n득템했어요 🛍️",
            ],
        }
    
    def generate_hashtags(
        self, 
        category: str, 
        keywords: List[str] = None,
        count: int = 15,
        include_seasonal: bool = True
    ) -> List[str]:
        """
        해시태그 생성
        
        Args:
            category: 카테고리 (food, travel, fashion, interior)
            keywords: 추가 키워드 리스트
            count: 생성할 해시태그 수
            include_seasonal: 시즌 해시태그 포함 여부
            
        Returns:
            해시태그 리스트
        """
        hashtags = []
        
        # 카테고리별 기본 해시태그
        if category in self.base_hashtags:
            hashtags.extend(random.sample(
                self.base_hashtags[category], 
                min(5, len(self.base_hashtags[category]))
            ))
        
        # 일반 해시태그
        hashtags.extend(random.sample(self.base_hashtags["general"], 3))
        
        # 시즌 해시태그
        if include_seasonal:
            month = datetime.now().month
            hashtags.extend(self.seasonal_hashtags.get(month, [])[:2])
        
        # 키워드 기반 해시태그
        if keywords:
            for kw in keywords[:5]:
                if not kw.startswith("#"):
                    kw = f"#{kw}"
                hashtags.append(kw)
        
        # 중복 제거 및 개수 제한
        hashtags = list(dict.fromkeys(hashtags))[:count]
        
        return hashtags
    
    def generate_caption(
        self,
        category: str,
        subject: str,
        description: str,
        style: str = "friendly"
    ) -> str:
        """
        캡션 생성
        
        Args:
            category: 카테고리
            subject: 주제 (음식명, 여행지명 등)
            description: 설명
            style: 스타일 (friendly, professional, casual)
            
        Returns:
            생성된 캡션
        """
        if category == "food":
            template = random.choice(self.caption_templates["food"])
            return template.format(food=subject, description=description)
        elif category == "travel":
            template = random.choice(self.caption_templates["travel"])
            return template.format(destination=subject, description=description)
        elif category in ["fashion", "interior"]:
            template = random.choice(self.caption_templates["item"])
            return template.format(item=subject, description=description)
        else:
            return f"{subject} ✨\n{description}"
    
    def generate_full_post(
        self,
        category: str,
        subject: str,
        description: str,
        keywords: List[str] = None
    ) -> Dict[str, Any]:
        """
        완전한 SNS 포스트 생성
        
        Args:
            category: 카테고리
            subject: 주제
            description: 설명
            keywords: 키워드 리스트
            
        Returns:
            캡션 + 해시태그가 포함된 포스트
        """
        caption = self.generate_caption(category, subject, description)
        hashtags = self.generate_hashtags(category, keywords)
        
        full_post = f"{caption}\n\n{' '.join(hashtags)}"
        
        return {
            "caption": caption,
            "hashtags": hashtags,
            "full_post": full_post,
            "character_count": len(full_post),
        }


if __name__ == "__main__":
    generator = CaptionGenerator()
    
    # 테스트
    post = generator.generate_full_post(
        category="food",
        subject="딸기",
        description="새콤달콤한 겨울 딸기로 요거트볼 만들었어요",
        keywords=["설향딸기", "겨울딸기", "비타민C"]
    )
    
    print("=== 생성된 포스트 ===")
    print(post["full_post"])
    print(f"\n총 {post['character_count']}자")
