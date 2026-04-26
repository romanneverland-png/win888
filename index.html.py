"""
Lucky Spin — Telegram Bot для запуска Mini App
Запуск: python bot.py
Требуется: pip install python-telegram-bot
"""

import os
import logging
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup, WebAppInfo
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

# === НАСТРОЙКИ ===
BOT_TOKEN = os.environ.get("BOT_TOKEN", "ВСТАВЬ_ТОКЕН_СЮДА")

# ЗАМЕНИ на свой GitHub Pages URL:
WEBAPP_URL = "https://ТВОЙ_USERNAME.github.io/lucky-spin-app/"

# Логирование
logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO
)
logger = logging.getLogger(__name__)


# === ОБРАБОТЧИКИ ===

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Приветствие + кнопка запуска Mini App"""
    user = update.effective_user
    
    # Логируем нового участника
    logger.info(f"Новый участник: {user.id} | {user.first_name} | @{user.username}")
    
    keyboard = InlineKeyboardMarkup([
        [InlineKeyboardButton(
            text="🎰 Играть в Lucky Spin",
            web_app=WebAppInfo(url=WEBAPP_URL)
        )],
    ])
    
    await update.message.reply_text(
        f"Привет, {user.first_name}! 👋\n\n"
        f"🎰 *Lucky Spin* — крути барабаны и выигрывай!\n\n"
        f"Нажми кнопку ниже, чтобы начать игру.\n"
        f"Удачи! 🍀",
        reply_markup=keyboard,
        parse_mode="Markdown"
    )


async def help_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Справка"""
    await update.message.reply_text(
        "🎰 *Lucky Spin — Справка*\n\n"
        "• Каждый спин стоит 10 монет\n"
        "• Стартовый баланс: 1000 монет\n"
        "• 3 одинаковых = ДЖЕКПОТ!\n"
        "• 2 одинаковых = малый выигрыш\n"
        "• 🍀 или ⭐ = бонус\n"
        "• Бонусные награды на 5, 15, 30, 50, 75 и 100 спинах\n\n"
        "📊 Нажми кнопку «Экспорт» в игре, чтобы скачать свою статистику.\n\n"
        "Отправь /play чтобы начать!",
        parse_mode="Markdown"
    )


async def play(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Быстрый запуск игры"""
    keyboard = InlineKeyboardMarkup([
        [InlineKeyboardButton(
            text="🎰 Открыть Lucky Spin",
            web_app=WebAppInfo(url=WEBAPP_URL)
        )],
    ])
    
    await update.message.reply_text(
        "🎰 Жми кнопку и крути!",
        reply_markup=keyboard
    )


async def handle_webapp_data(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Приём данных из Mini App (если будет серверный сбор)"""
    data = update.effective_message.web_app_data.data
    user = update.effective_user
    logger.info(f"WebApp data от {user.id}: {data}")
    
    await update.message.reply_text(
        "📊 Данные сессии получены! Спасибо за участие в эксперименте."
    )


async def stats(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Показывает сколько участников присоединилось (из логов)"""
    await update.message.reply_text(
        "📊 Статистика доступна в логах бота.\n"
        "Каждый участник может экспортировать свои данные из игры в CSV."
    )


# === ЗАПУСК ===

def main():
    if BOT_TOKEN == "ВСТАВЬ_ТОКЕН_СЮДА":
        print("❌ Ошибка: установи BOT_TOKEN!")
        print("   Вариант 1: замени значение в bot.py")
        print('   Вариант 2: [Environment]::SetEnvironmentVariable("BOT_TOKEN", "твой_токен", "User")')
        return
    
    if "ТВОЙ_USERNAME" in WEBAPP_URL:
        print("⚠️  Замени WEBAPP_URL на свой GitHub Pages URL!")
        print("   Пример: https://roman123.github.io/lucky-spin-app/")
        return

    print("🎰 Lucky Spin Bot запущен!")
    print(f"   WebApp URL: {WEBAPP_URL}")
    print("   Нажми Ctrl+C для остановки\n")
    
    app = Application.builder().token(BOT_TOKEN).build()
    
    # Команды
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_cmd))
    app.add_handler(CommandHandler("play", play))
    app.add_handler(CommandHandler("stats", stats))
    
    # Данные из Mini App
    app.add_handler(MessageHandler(filters.StatusUpdate.WEB_APP_DATA, handle_webapp_data))
    
    # Запуск
    app.run_polling(allowed_updates=Update.ALL_TYPES)


if __name__ == "__main__":
    main()
