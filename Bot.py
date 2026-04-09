import asyncio
import logging
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from aiogram.types import WebAppInfo, ReplyKeyboardMarkup, KeyboardButton

# Токеніңіз
TOKEN = "8715673909:AAGt7CLncsAbIf-n5wxRuZKGWPZlRSZWG84"
# Интерфейстің сілтемесі (Render берген сілтеме)
WEBAPP_URL = "https://taxikzo.onrender.com" 

logging.basicConfig(level=logging.INFO)
bot = Bot(token=TOKEN)
dp = Dispatcher()

@dp.message(Command("start"))
async def start_handler(message: types.Message):
    # Интерфейс ашатын батырма
    kb = [
        [KeyboardButton(text="Такси шақыру 🚕", web_app=WebAppInfo(url=WEBAPP_URL))]
    ]
    keyboard = ReplyKeyboardMarkup(keyboard=kb, resize_keyboard=True)
    
    await message.answer(
        "Сәлем! Такси боты іске қосылды. \n\nИнтерфейсті ашу үшін төмендегі батырманы басыңыз 👇",
        reply_markup=keyboard
    )

async def main():
    logging.info("Бот қосылды...")
    await dp.start_polling(bot)

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except (KeyboardInterrupt, SystemExit):
        pass
