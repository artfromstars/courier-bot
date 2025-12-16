import asyncio
from aiogram import Bot, Dispatcher
from aiogram.filters import Command
from aiogram.types import Message

TOKEN = "8228024861:AAEVPLpdqKNBpFwCWgrTcyuaobmWIZ_wdIE"

bot = Bot(token=TOKEN)
dp = Dispatcher()


@dp.message(Command("start"))
async def start_handler(message: Message):
    await message.answer("🚀 Бот на aiogram 3 работает!")


async def main():
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())