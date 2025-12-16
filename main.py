import os
from aiogram import Bot, Dispatcher, types
from aiogram.filters import CommandStart
import asyncio

BOT_TOKEN = os.getenv("BOT_TOKEN")

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()


@dp.message(CommandStart())
async def start(message: types.Message):
    await message.answer(
        "Отправь данные в формате:\n\n"
        "08.12\n"
        "2762\n"
        "6.5\n"
        "21"
    )


@dp.message()
async def calculate(message: types.Message):
    lines = message.text.strip().split("\n")

    if len(lines) != 4:
        await message.answer(
            "❌ Неверный формат.\n\n"
            "Нужно 4 строки:\n"
            "дата\nвыручка\nчасы\nзаказы"
        )
        return

    date = lines[0]

    try:
        revenue = float(lines[1])
        hours = float(lines[2])
        orders = int(lines[3])
    except ValueError:
        await message.answer("❌ Во 2–4 строках должны быть числа.")
        return

    if hours <= 0 or orders <= 0:
        await message.answer("❌ Часы и заказы должны быть больше нуля.")
        return

    per_hour = revenue / hours
    per_order = revenue / orders

    await message.answer(
        f"📅 {date}\n"
        f"💰 Выручка: {revenue:.0f}\n"
        f"⏱ Часы: {hours}\n"
        f"📦 Заказы: {orders}\n\n"
        f"📊 Итог:\n"
        f"— ₽/час: {per_hour:.0f}\n"
        f"— ₽/заказ: {per_order:.0f}"
    )


async def main():
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
