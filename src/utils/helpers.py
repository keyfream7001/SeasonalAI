"""
유틸리티 함수들
"""
from datetime import datetime
from pathlib import Path
from typing import Optional
import re


def format_markdown(text: str) -> str:
    """
    텔레그램 마크다운 형식으로 변환
    
    Args:
        text: 원본 텍스트
        
    Returns:
        마크다운 형식 텍스트
    """
    # 특수 문자 이스케이프
    special_chars = ['_', '*', '[', ']', '(', ')', '~', '`', '>', '#', '+', '-', '=', '|', '{', '}', '.', '!']
    
    for char in special_chars:
        text = text.replace(char, f'\\{char}')
    
    return text


def format_date_korean(date: datetime = None) -> str:
    """
    한국어 날짜 형식으로 변환
    
    Args:
        date: datetime 객체 (기본값: 현재)
        
    Returns:
        "2024년 1월 15일 월요일" 형식 문자열
    """
    if date is None:
        date = datetime.now()
    
    weekdays = ['월', '화', '수', '목', '금', '토', '일']
    weekday = weekdays[date.weekday()]
    
    return f"{date.year}년 {date.month}월 {date.day}일 {weekday}요일"


def get_week_of_month(date: datetime = None) -> int:
    """
    해당 월의 몇 번째 주인지 반환
    
    Args:
        date: datetime 객체 (기본값: 현재)
        
    Returns:
        주 번호 (1-5)
    """
    if date is None:
        date = datetime.now()
    
    first_day = date.replace(day=1)
    adjusted_day = date.day + first_day.weekday()
    return (adjusted_day - 1) // 7 + 1


def truncate_text(text: str, max_length: int = 280) -> str:
    """
    텍스트를 지정된 길이로 자르기
    
    Args:
        text: 원본 텍스트
        max_length: 최대 길이
        
    Returns:
        잘린 텍스트
    """
    if len(text) <= max_length:
        return text
    
    # 단어 단위로 자르기
    truncated = text[:max_length - 3]
    last_space = truncated.rfind(' ')
    
    if last_space > max_length * 0.7:
        truncated = truncated[:last_space]
    
    return truncated + "..."


def save_to_file(content: str, filename: str, directory: Path = None) -> Path:
    """
    콘텐츠를 파일로 저장
    
    Args:
        content: 저장할 내용
        filename: 파일명
        directory: 저장 디렉토리 (기본값: output/)
        
    Returns:
        저장된 파일 경로
    """
    if directory is None:
        directory = Path(__file__).parent.parent.parent / "output"
    
    directory.mkdir(parents=True, exist_ok=True)
    filepath = directory / filename
    
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)
    
    return filepath


def clean_hashtags(text: str) -> list:
    """
    텍스트에서 해시태그 추출
    
    Args:
        text: 해시태그가 포함된 텍스트
        
    Returns:
        해시태그 리스트
    """
    pattern = r'#[\w가-힣]+'
    hashtags = re.findall(pattern, text)
    return list(set(hashtags))


def get_season(month: int = None) -> str:
    """
    월에 해당하는 계절 반환
    
    Args:
        month: 월 (1-12)
        
    Returns:
        계절 이름
    """
    if month is None:
        month = datetime.now().month
    
    if month in [3, 4, 5]:
        return "봄"
    elif month in [6, 7, 8]:
        return "여름"
    elif month in [9, 10, 11]:
        return "가을"
    else:
        return "겨울"


def format_for_instagram(content: str, hashtags: list = None) -> str:
    """
    인스타그램 포맷으로 변환
    
    Args:
        content: 본문 내용
        hashtags: 해시태그 리스트
        
    Returns:
        인스타그램용 포맷 텍스트
    """
    # 본문 정리
    formatted = content.strip()
    
    # 줄바꿈 정리 (인스타는 연속 줄바꿈 지원)
    formatted = re.sub(r'\n{3,}', '\n\n', formatted)
    
    # 해시태그 추가
    if hashtags:
        formatted += "\n\n" + " ".join(hashtags)
    
    return formatted


if __name__ == "__main__":
    # 테스트
    print(f"오늘 날짜: {format_date_korean()}")
    print(f"이번 주: {get_week_of_month()}번째 주")
    print(f"현재 계절: {get_season()}")
    
    test_text = "이것은 아주 긴 텍스트입니다. " * 20
    print(f"잘린 텍스트: {truncate_text(test_text, 50)}")
