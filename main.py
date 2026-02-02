"""
SeasonalAI - 제철 콘텐츠 자동화 서비스
메인 진입점
"""
import argparse
import asyncio
from datetime import datetime

from src.scrapers.seasonal_data import SeasonalDataProvider
from src.generators.content_generator import ContentGenerator, MockContentGenerator
from src.generators.caption_generator import CaptionGenerator
from src.utils.package_exporter import PackageExporter
from src.bot.telegram_bot import SeasonalBot
import config


def show_seasonal_info(month: int = None):
    """현재 제철 정보 출력"""
    provider = SeasonalDataProvider()
    data = provider.get_all_seasonal_data(month)
    
    print(f"\n🌿 {data['month_name']} 제철 정보")
    print("=" * 50)
    
    print("\n🍽️ 제철 음식:")
    for food in data['foods'][:5]:
        print(f"  • {food['name']} ({food['category']}) - {food['benefits']}")
    
    print("\n✈️ 추천 여행지:")
    for travel in data['travel']:
        print(f"  • {travel['name']} - {travel['theme']}")
        print(f"    스팟: {', '.join(travel['spots'][:3])}")
    
    print("\n👗 시즌 아이템:")
    for item in data['items']:
        print(f"  • {item['name']} ({item['category']}, {item['style']})")


def generate_content(topic: str, use_mock: bool = False):
    """콘텐츠 생성"""
    if use_mock or not config.OPENAI_API_KEY:
        generator = MockContentGenerator()
        print("⚠️ Mock 생성기 사용 중 (OpenAI API 키 없음)")
    else:
        generator = ContentGenerator(config.OPENAI_API_KEY)
    
    print(f"\n✍️ '{topic}' 콘텐츠 생성 중...")
    content = generator.generate_quick_post(topic)
    print("\n" + "=" * 50)
    print(content)
    print("=" * 50)


def generate_weekly_package(month: int = None, export: bool = True):
    """주간 패키지 생성"""
    if not config.OPENAI_API_KEY:
        print("⚠️ OpenAI API 키가 필요합니다. Mock 데이터로 생성합니다.")
        generator = MockContentGenerator()
    else:
        generator = ContentGenerator(config.OPENAI_API_KEY)
    
    print(f"\n📦 주간 콘텐츠 패키지 생성 중...")
    print("   (API 호출로 인해 1-2분 소요될 수 있습니다)")
    
    package = generator.generate_weekly_package(month)
    
    print(f"\n✅ {package['month_name']} 주간 패키지 생성 완료!")
    print(f"   • 제철 음식 콘텐츠: {len(package['food_contents'])}개")
    print(f"   • 여행지 콘텐츠: {len(package['travel_contents'])}개")
    print(f"   • 시즌 아이템 콘텐츠: 1개")
    
    if export:
        exporter = PackageExporter()
        md_path = exporter.export_to_markdown(package)
        html_path = exporter.export_to_html(package)
        
        print(f"\n📁 파일 저장 완료:")
        print(f"   • Markdown: {md_path}")
        print(f"   • HTML: {html_path}")
    
    return package


def run_bot():
    """텔레그램 봇 실행"""
    if not config.TELEGRAM_BOT_TOKEN:
        print("❌ 텔레그램 봇 토큰이 설정되지 않았습니다.")
        print("   .env 파일에 TELEGRAM_BOT_TOKEN을 설정해주세요.")
        return
    
    print("🤖 SeasonalAI 텔레그램 봇을 시작합니다...")
    bot = SeasonalBot(
        token=config.TELEGRAM_BOT_TOKEN,
        openai_key=config.OPENAI_API_KEY
    )
    bot.run()


def main():
    """메인 함수"""
    parser = argparse.ArgumentParser(
        description="SeasonalAI - 제철 콘텐츠 자동화 서비스",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
예시:
  python main.py info                    # 현재 제철 정보 보기
  python main.py info --month 3          # 3월 제철 정보 보기
  python main.py generate "딸기 브런치"  # 콘텐츠 생성
  python main.py weekly                  # 주간 패키지 생성
  python main.py bot                     # 텔레그램 봇 실행
        """
    )
    
    subparsers = parser.add_subparsers(dest="command", help="명령어")
    
    # info 명령어
    info_parser = subparsers.add_parser("info", help="제철 정보 보기")
    info_parser.add_argument("--month", "-m", type=int, help="월 지정 (1-12)")
    
    # generate 명령어
    gen_parser = subparsers.add_parser("generate", help="콘텐츠 생성")
    gen_parser.add_argument("topic", type=str, help="생성할 콘텐츠 주제")
    gen_parser.add_argument("--mock", action="store_true", help="Mock 생성기 사용")
    
    # weekly 명령어
    weekly_parser = subparsers.add_parser("weekly", help="주간 패키지 생성")
    weekly_parser.add_argument("--month", "-m", type=int, help="월 지정 (1-12)")
    weekly_parser.add_argument("--no-export", action="store_true", help="파일 저장 안함")
    
    # bot 명령어
    subparsers.add_parser("bot", help="텔레그램 봇 실행")
    
    args = parser.parse_args()
    
    if args.command == "info":
        show_seasonal_info(args.month)
    elif args.command == "generate":
        generate_content(args.topic, args.mock)
    elif args.command == "weekly":
        generate_weekly_package(args.month, not args.no_export)
    elif args.command == "bot":
        run_bot()
    else:
        parser.print_help()
        print("\n💡 빠른 시작: python main.py info")


if __name__ == "__main__":
    main()
