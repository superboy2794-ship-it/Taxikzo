import asyncio
import logging
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command

# Токеніңіз
TOKEN = "8715673909:AAGt7CLncsAbIf-n5wxRuZKGWPZlRSZWG84"

logging.basicConfig(level=logging.INFO)
bot = Bot(token=TOKEN)
dp = Dispatcher()

@dp.message(Command("start"))
async def start_handler(message: types.Message):
    await message.answer("Сәлем! Такси боты Render-де сәтті іске қосылды! 🚕")

async def main():
    print("Бот қосылды...")
    await dp.start_polling(bot)

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except (KeyboardInterrupt, SystemExit):
        print("Бот тоқтатылды")
