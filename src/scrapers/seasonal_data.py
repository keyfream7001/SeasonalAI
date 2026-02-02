"""
제철 정보 데이터 - 한국 기준 월별 제철 음식, 여행지, 패션 아이템
"""
from datetime import datetime
from typing import Dict, List, Any

# 월별 제철 음식 데이터 (한국 기준)
SEASONAL_FOODS: Dict[int, List[Dict[str, Any]]] = {
    1: [  # 1월
        {"name": "굴", "category": "해산물", "keywords": ["석화", "생굴", "굴전"], "benefits": "아연, 철분 풍부"},
        {"name": "명태", "category": "생선", "keywords": ["동태", "황태", "북어"], "benefits": "단백질, 비타민B"},
        {"name": "더덕", "category": "채소", "keywords": ["더덕구이", "더덕무침"], "benefits": "사포닌 풍부"},
        {"name": "시금치", "category": "채소", "keywords": ["시금치나물", "겨울시금치"], "benefits": "철분, 엽산"},
        {"name": "한라봉", "category": "과일", "keywords": ["제주한라봉", "감귤"], "benefits": "비타민C"},
    ],
    2: [  # 2월
        {"name": "딸기", "category": "과일", "keywords": ["설향딸기", "겨울딸기"], "benefits": "비타민C, 안토시아닌"},
        {"name": "바지락", "category": "해산물", "keywords": ["바지락칼국수", "조개"], "benefits": "철분, 타우린"},
        {"name": "꼬막", "category": "해산물", "keywords": ["꼬막무침", "피꼬막"], "benefits": "철분, 단백질"},
        {"name": "우엉", "category": "채소", "keywords": ["우엉조림", "우엉차"], "benefits": "식이섬유"},
        {"name": "냉이", "category": "채소", "keywords": ["냉이된장국", "봄나물"], "benefits": "비타민A, 칼슘"},
    ],
    3: [  # 3월
        {"name": "봄동", "category": "채소", "keywords": ["봄동겉절이", "봄나물"], "benefits": "비타민C, 식이섬유"},
        {"name": "달래", "category": "채소", "keywords": ["달래무침", "달래장"], "benefits": "알리신, 비타민C"},
        {"name": "주꾸미", "category": "해산물", "keywords": ["주꾸미볶음", "봄주꾸미"], "benefits": "타우린, 오메가3"},
        {"name": "도다리", "category": "생선", "keywords": ["도다리쑥국", "봄도다리"], "benefits": "단백질"},
        {"name": "쑥", "category": "채소", "keywords": ["쑥개떡", "쑥국"], "benefits": "철분, 엽록소"},
    ],
    4: [  # 4월
        {"name": "미나리", "category": "채소", "keywords": ["미나리무침", "미나리강회"], "benefits": "해독작용, 비타민"},
        {"name": "두릅", "category": "채소", "keywords": ["두릅튀김", "두릅장아찌"], "benefits": "사포닌, 비타민C"},
        {"name": "키조개", "category": "해산물", "keywords": ["키조개관자", "조개구이"], "benefits": "단백질, 철분"},
        {"name": "멍게", "category": "해산물", "keywords": ["멍게비빔밥", "멍게회"], "benefits": "아미노산"},
        {"name": "참외", "category": "과일", "keywords": ["성주참외", "초여름과일"], "benefits": "수분, 칼륨"},
    ],
    5: [  # 5월
        {"name": "체리", "category": "과일", "keywords": ["미국체리", "초여름과일"], "benefits": "안토시아닌, 멜라토닌"},
        {"name": "애호박", "category": "채소", "keywords": ["애호박전", "호박나물"], "benefits": "비타민A, 식이섬유"},
        {"name": "오이", "category": "채소", "keywords": ["오이소박이", "오이무침"], "benefits": "수분, 칼륨"},
        {"name": "병어", "category": "생선", "keywords": ["병어조림", "병어구이"], "benefits": "오메가3, 단백질"},
        {"name": "전복", "category": "해산물", "keywords": ["전복죽", "전복구이"], "benefits": "타우린, 철분"},
    ],
    6: [  # 6월
        {"name": "수박", "category": "과일", "keywords": ["여름수박", "애플수박"], "benefits": "수분, 리코펜"},
        {"name": "복숭아", "category": "과일", "keywords": ["백도", "황도"], "benefits": "비타민C, 식이섬유"},
        {"name": "매실", "category": "과일", "keywords": ["매실청", "매실장아찌"], "benefits": "구연산, 피로회복"},
        {"name": "민어", "category": "생선", "keywords": ["민어회", "민어매운탕"], "benefits": "단백질, DHA"},
        {"name": "장어", "category": "생선", "keywords": ["장어구이", "풍천장어"], "benefits": "비타민A, 오메가3"},
    ],
    7: [  # 7월
        {"name": "포도", "category": "과일", "keywords": ["샤인머스캣", "캠벨포도"], "benefits": "폴리페놀, 레스베라트롤"},
        {"name": "자두", "category": "과일", "keywords": ["홍자두", "여름과일"], "benefits": "안토시아닌, 식이섬유"},
        {"name": "옥수수", "category": "채소", "keywords": ["찰옥수수", "단옥수수"], "benefits": "식이섬유, 비타민B"},
        {"name": "전어", "category": "생선", "keywords": ["전어구이", "전어회"], "benefits": "오메가3, 칼슘"},
        {"name": "낙지", "category": "해산물", "keywords": ["낙지볶음", "세발낙지"], "benefits": "타우린, 철분"},
    ],
    8: [  # 8월
        {"name": "배", "category": "과일", "keywords": ["원황배", "신고배"], "benefits": "수분, 식이섬유"},
        {"name": "토마토", "category": "채소", "keywords": ["방울토마토", "완숙토마토"], "benefits": "리코펜, 비타민C"},
        {"name": "가지", "category": "채소", "keywords": ["가지나물", "가지볶음"], "benefits": "안토시아닌"},
        {"name": "고등어", "category": "생선", "keywords": ["고등어구이", "고등어조림"], "benefits": "오메가3, DHA"},
        {"name": "오징어", "category": "해산물", "keywords": ["오징어볶음", "오징어회"], "benefits": "타우린, 단백질"},
    ],
    9: [  # 9월
        {"name": "사과", "category": "과일", "keywords": ["부사", "홍로사과"], "benefits": "식이섬유, 비타민C"},
        {"name": "대하", "category": "해산물", "keywords": ["대하구이", "왕새우"], "benefits": "단백질, 타우린"},
        {"name": "꽃게", "category": "해산물", "keywords": ["꽃게찜", "꽃게탕"], "benefits": "단백질, 키토산"},
        {"name": "고구마", "category": "채소", "keywords": ["군고구마", "호박고구마"], "benefits": "베타카로틴, 식이섬유"},
        {"name": "송이버섯", "category": "채소", "keywords": ["송이구이", "가을버섯"], "benefits": "단백질, 식이섬유"},
    ],
    10: [  # 10월
        {"name": "감", "category": "과일", "keywords": ["단감", "홍시"], "benefits": "비타민C, 베타카로틴"},
        {"name": "밤", "category": "견과", "keywords": ["군밤", "밤조림"], "benefits": "비타민B, 탄수화물"},
        {"name": "배추", "category": "채소", "keywords": ["김장배추", "가을배추"], "benefits": "비타민C, 식이섬유"},
        {"name": "대게", "category": "해산물", "keywords": ["대게찜", "영덕대게"], "benefits": "단백질, 아연"},
        {"name": "연어", "category": "생선", "keywords": ["연어회", "연어구이"], "benefits": "오메가3, 비타민D"},
    ],
    11: [  # 11월
        {"name": "무", "category": "채소", "keywords": ["무생채", "깍두기"], "benefits": "소화효소, 비타민C"},
        {"name": "유자", "category": "과일", "keywords": ["유자청", "유자차"], "benefits": "비타민C, 구연산"},
        {"name": "과메기", "category": "생선", "keywords": ["포항과메기", "겨울별미"], "benefits": "오메가3, DHA"},
        {"name": "아귀", "category": "생선", "keywords": ["아귀찜", "아귀탕"], "benefits": "콜라겐, 단백질"},
        {"name": "표고버섯", "category": "채소", "keywords": ["표고볶음", "버섯전골"], "benefits": "비타민D, 식이섬유"},
    ],
    12: [  # 12월
        {"name": "귤", "category": "과일", "keywords": ["제주귤", "감귤"], "benefits": "비타민C, 구연산"},
        {"name": "대구", "category": "생선", "keywords": ["대구탕", "대구전"], "benefits": "단백질, 비타민B"},
        {"name": "홍합", "category": "해산물", "keywords": ["홍합탕", "홍합밥"], "benefits": "철분, 아연"},
        {"name": "시래기", "category": "채소", "keywords": ["시래기국", "시래기나물"], "benefits": "식이섬유, 칼슘"},
        {"name": "콩나물", "category": "채소", "keywords": ["콩나물국", "콩나물무침"], "benefits": "아스파라긴산"},
    ],
}

# 월별 추천 여행지
SEASONAL_TRAVEL: Dict[int, List[Dict[str, Any]]] = {
    1: [
        {"name": "강원도 평창", "theme": "겨울스포츠", "spots": ["알펜시아", "휘닉스파크", "대관령양떼목장"], "hashtags": ["평창여행", "스키여행", "겨울여행"]},
        {"name": "제주도", "theme": "겨울바다", "spots": ["성산일출봉", "한라산", "협재해변"], "hashtags": ["제주여행", "겨울제주", "한라산등반"]},
    ],
    2: [
        {"name": "여수", "theme": "동백꽃", "spots": ["오동도", "여수밤바다", "향일암"], "hashtags": ["여수여행", "동백꽃", "여수밤바다"]},
        {"name": "광양", "theme": "매화축제", "spots": ["섬진강매화마을", "백운산"], "hashtags": ["광양매화", "매화축제", "봄꽃여행"]},
    ],
    3: [
        {"name": "진해", "theme": "벚꽃", "spots": ["경화역", "여좌천", "진해루"], "hashtags": ["진해벚꽃", "벚꽃축제", "봄여행"]},
        {"name": "경주", "theme": "봄나들이", "spots": ["첨성대", "대릉원", "동궁과월지"], "hashtags": ["경주여행", "경주벚꽃", "역사여행"]},
    ],
    4: [
        {"name": "순천", "theme": "정원여행", "spots": ["순천만국가정원", "순천만습지", "낙안읍성"], "hashtags": ["순천만", "정원여행", "봄꽃"]},
        {"name": "담양", "theme": "대나무숲", "spots": ["죽녹원", "메타세쿼이아길", "소쇄원"], "hashtags": ["담양여행", "죽녹원", "메타세쿼이아"]},
    ],
    5: [
        {"name": "통영", "theme": "바다여행", "spots": ["동피랑벽화마을", "케이블카", "미륵산"], "hashtags": ["통영여행", "동피랑", "남해바다"]},
        {"name": "가평", "theme": "자연휴양", "spots": ["남이섬", "쁘띠프랑스", "아침고요수목원"], "hashtags": ["가평여행", "남이섬", "수목원"]},
    ],
    6: [
        {"name": "부산", "theme": "여름바다", "spots": ["해운대", "광안리", "감천문화마을"], "hashtags": ["부산여행", "해운대", "여름바다"]},
        {"name": "강릉", "theme": "커피여행", "spots": ["강릉커피거리", "경포대", "주문진"], "hashtags": ["강릉여행", "강릉커피", "동해바다"]},
    ],
    7: [
        {"name": "속초", "theme": "피서", "spots": ["설악산", "속초해변", "아바이마을"], "hashtags": ["속초여행", "설악산", "피서여행"]},
        {"name": "울릉도", "theme": "섬여행", "spots": ["독도", "나리분지", "봉래폭포"], "hashtags": ["울릉도", "독도여행", "섬여행"]},
    ],
    8: [
        {"name": "제주도", "theme": "여름휴가", "spots": ["함덕해수욕장", "우도", "성산일출봉"], "hashtags": ["제주여행", "여름제주", "제주바다"]},
        {"name": "양양", "theme": "서핑", "spots": ["죽도해변", "낙산사", "서피비치"], "hashtags": ["양양서핑", "죽도해변", "서핑여행"]},
    ],
    9: [
        {"name": "안동", "theme": "한옥체험", "spots": ["하회마을", "월영교", "안동찜닭골목"], "hashtags": ["안동여행", "하회마을", "한옥스테이"]},
        {"name": "전주", "theme": "한옥마을", "spots": ["전주한옥마을", "경기전", "전동성당"], "hashtags": ["전주여행", "전주한옥마을", "비빔밥"]},
    ],
    10: [
        {"name": "설악산", "theme": "단풍", "spots": ["권금성", "비선대", "신흥사"], "hashtags": ["설악산단풍", "가을여행", "단풍여행"]},
        {"name": "내장산", "theme": "단풍", "spots": ["내장산국립공원", "우화정", "내장사"], "hashtags": ["내장산단풍", "전라도여행", "가을단풍"]},
    ],
    11: [
        {"name": "지리산", "theme": "억새", "spots": ["노고단", "천왕봉", "뱀사골"], "hashtags": ["지리산", "억새여행", "가을산행"]},
        {"name": "화담숲", "theme": "가을정원", "spots": ["모노레일", "분재원", "자작나무숲"], "hashtags": ["화담숲", "가을나들이", "경기도여행"]},
    ],
    12: [
        {"name": "무주", "theme": "스키", "spots": ["무주리조트", "덕유산", "적상산"], "hashtags": ["무주스키", "겨울여행", "덕유산"]},
        {"name": "태안", "theme": "겨울바다", "spots": ["만리포해변", "꽃지해변", "안면도"], "hashtags": ["태안여행", "겨울바다", "서해안"]},
    ],
}

# 월별 패션/인테리어 아이템
SEASONAL_ITEMS: Dict[int, List[Dict[str, Any]]] = {
    1: [
        {"name": "롱패딩", "category": "패션", "style": "캐주얼"},
        {"name": "니트 머플러", "category": "패션", "style": "따뜻한"},
        {"name": "가습기", "category": "인테리어", "style": "미니멀"},
        {"name": "전기장판", "category": "인테리어", "style": "실용적"},
    ],
    2: [
        {"name": "트렌치코트", "category": "패션", "style": "클래식"},
        {"name": "봄니트", "category": "패션", "style": "레이어드"},
        {"name": "꽃화분", "category": "인테리어", "style": "봄분위기"},
        {"name": "디퓨저", "category": "인테리어", "style": "향기"},
    ],
    3: [
        {"name": "자켓", "category": "패션", "style": "봄자켓"},
        {"name": "스니커즈", "category": "패션", "style": "캐주얼"},
        {"name": "커튼", "category": "인테리어", "style": "밝은톤"},
        {"name": "러그", "category": "인테리어", "style": "봄분위기"},
    ],
    4: [
        {"name": "린넨셔츠", "category": "패션", "style": "시원한"},
        {"name": "가디건", "category": "패션", "style": "레이어드"},
        {"name": "화병", "category": "인테리어", "style": "꽃꽂이"},
        {"name": "테이블러너", "category": "인테리어", "style": "봄맞이"},
    ],
    5: [
        {"name": "반팔티", "category": "패션", "style": "캐주얼"},
        {"name": "선글라스", "category": "패션", "style": "여름준비"},
        {"name": "선풍기", "category": "인테리어", "style": "레트로"},
        {"name": "대나무소품", "category": "인테리어", "style": "시원한"},
    ],
    6: [
        {"name": "린넨팬츠", "category": "패션", "style": "시원한"},
        {"name": "샌들", "category": "패션", "style": "여름"},
        {"name": "대나무발", "category": "인테리어", "style": "여름인테리어"},
        {"name": "유리소품", "category": "인테리어", "style": "청량한"},
    ],
    7: [
        {"name": "수영복", "category": "패션", "style": "바캉스"},
        {"name": "래쉬가드", "category": "패션", "style": "스포티"},
        {"name": "아이스메이커", "category": "인테리어", "style": "실용"},
        {"name": "블라인드", "category": "인테리어", "style": "차광"},
    ],
    8: [
        {"name": "반바지", "category": "패션", "style": "캐주얼"},
        {"name": "밀짚모자", "category": "패션", "style": "휴양지"},
        {"name": "에어컨", "category": "인테리어", "style": "필수"},
        {"name": "쿨매트", "category": "인테리어", "style": "시원한"},
    ],
    9: [
        {"name": "가을자켓", "category": "패션", "style": "트렌디"},
        {"name": "로퍼", "category": "패션", "style": "클래식"},
        {"name": "캔들", "category": "인테리어", "style": "무드등"},
        {"name": "담요", "category": "인테리어", "style": "아늑한"},
    ],
    10: [
        {"name": "코트", "category": "패션", "style": "가을코트"},
        {"name": "부츠", "category": "패션", "style": "앵클부츠"},
        {"name": "할로윈소품", "category": "인테리어", "style": "시즌"},
        {"name": "따뜻한조명", "category": "인테리어", "style": "무드"},
    ],
    11: [
        {"name": "패딩", "category": "패션", "style": "숏패딩"},
        {"name": "목폴라", "category": "패션", "style": "따뜻한"},
        {"name": "전기히터", "category": "인테리어", "style": "난방"},
        {"name": "크리스마스트리", "category": "인테리어", "style": "시즌"},
    ],
    12: [
        {"name": "롱코트", "category": "패션", "style": "겨울코트"},
        {"name": "장갑&비니", "category": "패션", "style": "방한"},
        {"name": "가랜드", "category": "인테리어", "style": "연말"},
        {"name": "벽난로", "category": "인테리어", "style": "분위기"},
    ],
}


class SeasonalDataProvider:
    """제철 정보 제공자 클래스"""
    
    def __init__(self):
        self.foods = SEASONAL_FOODS
        self.travel = SEASONAL_TRAVEL
        self.items = SEASONAL_ITEMS
    
    def get_current_month(self) -> int:
        """현재 월 반환"""
        return datetime.now().month
    
    def get_seasonal_foods(self, month: int = None) -> List[Dict[str, Any]]:
        """해당 월의 제철 음식 반환"""
        if month is None:
            month = self.get_current_month()
        return self.foods.get(month, [])
    
    def get_seasonal_travel(self, month: int = None) -> List[Dict[str, Any]]:
        """해당 월의 추천 여행지 반환"""
        if month is None:
            month = self.get_current_month()
        return self.travel.get(month, [])
    
    def get_seasonal_items(self, month: int = None) -> List[Dict[str, Any]]:
        """해당 월의 시즌 아이템 반환"""
        if month is None:
            month = self.get_current_month()
        return self.items.get(month, [])
    
    def get_all_seasonal_data(self, month: int = None) -> Dict[str, Any]:
        """해당 월의 모든 제철 정보 반환"""
        if month is None:
            month = self.get_current_month()
        
        return {
            "month": month,
            "month_name": f"{month}월",
            "foods": self.get_seasonal_foods(month),
            "travel": self.get_seasonal_travel(month),
            "items": self.get_seasonal_items(month),
        }


if __name__ == "__main__":
    provider = SeasonalDataProvider()
    data = provider.get_all_seasonal_data()
    print(f"현재 {data['month_name']} 제철 정보:")
    print(f"- 음식: {[f['name'] for f in data['foods'][:3]]}")
    print(f"- 여행지: {[t['name'] for t in data['travel']]}")
    print(f"- 아이템: {[i['name'] for i in data['items']]}")
