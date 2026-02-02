"""
텔레그램 봇 - 콘텐츠 배달 및 명령어 처리
"""
import os
import logging
from typing import Optional
from datetime import datetime

from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    Application,
    CommandHandler,
    CallbackQueryHandler,
    ContextTypes,
    MessageHandler,
    filters,
)

from ..generators.content_generator import ContentGenerator, MockContentGenerator
from ..generators.caption_generator import CaptionGenerator
from ..scrapers.seasonal_data import SeasonalDataProvider

# 로깅 설정
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)


class SeasonalBot:
    """SeasonalAI 텔레그램 봇"""
    
    def __init__(self, token: str = None, openai_key: str = None):
        self.token = token or os.getenv("TELEGRAM_BOT_TOKEN")
        self.openai_key = openai_key or os.getenv("OPENAI_API_KEY")
        
        # 콘텐츠 생성기 초기화
        if self.openai_key:
            self.content_generator = ContentGenerator(self.openai_key)
        else:
            self.content_generator = MockContentGenerator()
            logger.warning("OpenAI API 키 없음 - Mock 생성기 사용")
        
        self.caption_generator = CaptionGenerator()
        self.seasonal_data = SeasonalDataProvider()
        
        # 봇 애플리케이션
        self.app: Optional[Application] = None
    
    async def start_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """시작 명령어"""
        welcome_text = """🌸 **SeasonalAI에 오신 것을 환영합니다!**

제철 콘텐츠 자동 생성 서비스입니다.
인스타그램, 블로그용 콘텐츠를 쉽게 만들어보세요!

**📋 사용 가능한 명령어:**
/food - 이번 달 제철 음식 보기
/travel - 추천 여행지 보기
/items - 시즌 아이템 추천
/weekly - 주간 콘텐츠 패키지
/post [주제] - 빠른 포스트 생성
/help - 도움말

원하는 메뉴를 선택하세요! 👇"""

        keyboard = [
            [
                InlineKeyboardButton("🍽️ 제철 음식", callback_data="menu_food"),
                InlineKeyboardButton("✈️ 여행지", callback_data="menu_travel"),
            ],
            [
                InlineKeyboardButton("👗 시즌 아이템", callback_data="menu_items"),
                InlineKeyboardButton("📦 주간 패키지", callback_data="menu_weekly"),
            ],
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)
        
        await update.message.reply_text(
            welcome_text,
            reply_markup=reply_markup,
            parse_mode="Markdown"
        )
    
    async def help_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """도움말 명령어"""
        help_text = """📖 **SeasonalAI 사용 가이드**

**🍽️ 제철 음식 (/food)**
현재 월의 제철 음식 3가지와 간단한 레시피, 
인스타그램 캡션을 제공합니다.

**✈️ 여행지 추천 (/travel)**
지금 가기 좋은 여행지와 포토스팟,
해시태그를 추천해드립니다.

**👗 시즌 아이템 (/items)**
계절에 맞는 패션/인테리어 아이템을
스타일링 팁과 함께 소개합니다.

**📦 주간 패키지 (/weekly)**
한 주간 사용할 수 있는 콘텐츠 모음!
음식 + 여행 + 아이템 올인원

**✍️ 빠른 포스트 (/post 주제)**
예: /post 겨울 딸기 브런치
원하는 주제로 즉시 포스트 생성!

**💡 팁:**
생성된 콘텐츠를 복사해서 바로 SNS에 올려보세요!"""

        await update.message.reply_text(help_text, parse_mode="Markdown")
    
    async def food_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """제철 음식 명령어"""
        await update.message.reply_text("🍽️ 제철 음식 정보를 불러오는 중...")
        
        data = self.seasonal_data.get_all_seasonal_data()
        foods = data['foods'][:3]
        
        response = f"🌿 **{data['month_name']} 제철 음식**\n\n"
        
        for i, food in enumerate(foods, 1):
            response += f"**{i}. {food['name']}** ({food['category']})\n"
            response += f"   🔑 {', '.join(food['keywords'][:3])}\n"
            response += f"   💪 {food['benefits']}\n\n"
        
        keyboard = []
        for food in foods:
            keyboard.append([
                InlineKeyboardButton(
                    f"📝 {food['name']} 콘텐츠 생성",
                    callback_data=f"food_{food['name']}"
                )
            ])
        
        reply_markup = InlineKeyboardMarkup(keyboard)
        await update.message.reply_text(
            response,
            reply_markup=reply_markup,
            parse_mode="Markdown"
        )
    
    async def travel_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """여행지 추천 명령어"""
        await update.message.reply_text("✈️ 추천 여행지를 불러오는 중...")
        
        data = self.seasonal_data.get_all_seasonal_data()
        travels = data['travel']
        
        response = f"🗺️ **{data['month_name']} 추천 여행지**\n\n"
        
        for dest in travels:
            response += f"📍 **{dest['name']}** - {dest['theme']}\n"
            response += f"   🎯 {', '.join(dest['spots'][:3])}\n"
            response += f"   #{'  #'.join(dest['hashtags'][:3])}\n\n"
        
        keyboard = []
        for dest in travels:
            keyboard.append([
                InlineKeyboardButton(
                    f"📝 {dest['name']} 콘텐츠 생성",
                    callback_data=f"travel_{dest['name']}"
                )
            ])
        
        reply_markup = InlineKeyboardMarkup(keyboard)
        await update.message.reply_text(
            response,
            reply_markup=reply_markup,
            parse_mode="Markdown"
        )
    
    async def items_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """시즌 아이템 명령어"""
        data = self.seasonal_data.get_all_seasonal_data()
        items = data['items']
        
        fashion_items = [i for i in items if i['category'] == '패션']
        interior_items = [i for i in items if i['category'] == '인테리어']
        
        response = f"👗 **{data['month_name']} 시즌 아이템**\n\n"
        
        response += "**🎨 패션 아이템**\n"
        for item in fashion_items:
            response += f"  • {item['name']} ({item['style']})\n"
        
        response += "\n**🏠 인테리어 아이템**\n"
        for item in interior_items:
            response += f"  • {item['name']} ({item['style']})\n"
        
        keyboard = [[
            InlineKeyboardButton(
                "📝 스타일링 콘텐츠 생성",
                callback_data="items_style"
            )
        ]]
        reply_markup = InlineKeyboardMarkup(keyboard)
        
        await update.message.reply_text(
            response,
            reply_markup=reply_markup,
            parse_mode="Markdown"
        )
    
    async def weekly_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """주간 패키지 명령어"""
        await update.message.reply_text(
            "📦 주간 콘텐츠 패키지를 생성하는 중...\n"
            "잠시만 기다려주세요! (약 1-2분 소요)"
        )
        
        try:
            package = self.content_generator.generate_weekly_package()
            
            response = f"📦 **{package['month_name']} 주간 콘텐츠 패키지**\n"
            response += f"생성일시: {package['generated_at'][:10]}\n\n"
            response += "=" * 30 + "\n\n"
            
            # 음식 콘텐츠 요약
            response += "**🍽️ 제철 음식 콘텐츠**\n"
            for fc in package['food_contents']:
                response += f"• {fc['food']['name']}\n"
            
            # 여행 콘텐츠 요약
            response += "\n**✈️ 여행지 콘텐츠**\n"
            for tc in package['travel_contents']:
                response += f"• {tc['destination']['name']}\n"
            
            response += "\n상세 콘텐츠를 받으시려면 아래 버튼을 눌러주세요!"
            
            keyboard = [
                [InlineKeyboardButton("📄 전체 내용 보기", callback_data="weekly_full")],
            ]
            reply_markup = InlineKeyboardMarkup(keyboard)
            
            await update.message.reply_text(
                response,
                reply_markup=reply_markup,
                parse_mode="Markdown"
            )
            
        except Exception as e:
            logger.error(f"주간 패키지 생성 오류: {e}")
            await update.message.reply_text(
                "❌ 패키지 생성 중 오류가 발생했습니다.\n"
                "잠시 후 다시 시도해주세요."
            )
    
    async def post_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """빠른 포스트 생성 명령어"""
        if not context.args:
            await update.message.reply_text(
                "✍️ 사용법: /post [주제]\n"
                "예: /post 겨울 딸기 브런치"
            )
            return
        
        topic = " ".join(context.args)
        await update.message.reply_text(f"✍️ '{topic}' 포스트를 생성하는 중...")
        
        try:
            post = self.content_generator.generate_quick_post(topic)
            await update.message.reply_text(
                f"📝 **생성된 포스트**\n\n{post}",
                parse_mode="Markdown"
            )
        except Exception as e:
            logger.error(f"포스트 생성 오류: {e}")
            await update.message.reply_text("❌ 포스트 생성 중 오류가 발생했습니다.")
    
    async def button_callback(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """인라인 버튼 콜백 처리"""
        query = update.callback_query
        await query.answer()
        
        data = query.data
        
        if data.startswith("menu_"):
            menu = data.replace("menu_", "")
            if menu == "food":
                await self.food_command(update, context)
            elif menu == "travel":
                await self.travel_command(update, context)
            elif menu == "items":
                await self.items_command(update, context)
            elif menu == "weekly":
                await self.weekly_command(update, context)
        
        elif data.startswith("food_"):
            food_name = data.replace("food_", "")
            await query.edit_message_text(f"🍽️ {food_name} 콘텐츠를 생성하는 중...")
            
            # 음식 데이터 찾기
            foods = self.seasonal_data.get_seasonal_foods()
            food = next((f for f in foods if f['name'] == food_name), None)
            
            if food:
                content = self.content_generator.generate_food_content(food)
                await query.edit_message_text(
                    f"🍽️ **{food_name} 콘텐츠**\n\n{content['generated_content'][:3500]}",
                    parse_mode="Markdown"
                )
        
        elif data.startswith("travel_"):
            dest_name = data.replace("travel_", "")
            await query.edit_message_text(f"✈️ {dest_name} 콘텐츠를 생성하는 중...")
            
            travels = self.seasonal_data.get_seasonal_travel()
            dest = next((t for t in travels if t['name'] == dest_name), None)
            
            if dest:
                content = self.content_generator.generate_travel_content(dest)
                await query.edit_message_text(
                    f"✈️ **{dest_name} 콘텐츠**\n\n{content['generated_content'][:3500]}",
                    parse_mode="Markdown"
                )
        
        elif data == "items_style":
            await query.edit_message_text("👗 스타일링 콘텐츠를 생성하는 중...")
            
            items = self.seasonal_data.get_seasonal_items()
            content = self.content_generator.generate_item_content(items)
            
            await query.edit_message_text(
                f"👗 **시즌 스타일링 가이드**\n\n{content['generated_content'][:3500]}",
                parse_mode="Markdown"
            )
    
    async def handle_message(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """일반 메시지 처리"""
        text = update.message.text
        
        # 간단한 키워드 응답
        if "제철" in text or "음식" in text:
            await update.message.reply_text(
                "🍽️ /food 명령어로 이번 달 제철 음식을 확인해보세요!"
            )
        elif "여행" in text or "여행지" in text:
            await update.message.reply_text(
                "✈️ /travel 명령어로 추천 여행지를 확인해보세요!"
            )
        else:
            await update.message.reply_text(
                "안녕하세요! 👋\n"
                "/help 명령어로 사용법을 확인해보세요."
            )
    
    def setup_handlers(self):
        """핸들러 설정"""
        self.app.add_handler(CommandHandler("start", self.start_command))
        self.app.add_handler(CommandHandler("help", self.help_command))
        self.app.add_handler(CommandHandler("food", self.food_command))
        self.app.add_handler(CommandHandler("travel", self.travel_command))
        self.app.add_handler(CommandHandler("items", self.items_command))
        self.app.add_handler(CommandHandler("weekly", self.weekly_command))
        self.app.add_handler(CommandHandler("post", self.post_command))
        self.app.add_handler(CallbackQueryHandler(self.button_callback))
        self.app.add_handler(MessageHandler(
            filters.TEXT & ~filters.COMMAND, 
            self.handle_message
        ))
    
    def run(self):
        """봇 실행"""
        if not self.token:
            logger.error("텔레그램 봇 토큰이 설정되지 않았습니다.")
            return
        
        self.app = Application.builder().token(self.token).build()
        self.setup_handlers()
        
        logger.info("SeasonalAI 봇을 시작합니다...")
        self.app.run_polling(allowed_updates=Update.ALL_TYPES)


if __name__ == "__main__":
    bot = SeasonalBot()
    bot.run()
