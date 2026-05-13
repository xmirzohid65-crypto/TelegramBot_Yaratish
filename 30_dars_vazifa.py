import asyncio

from aiogram import Bot, Dispatcher
from aiogram.filters import Command
from aiogram.types import Message
import aiohttp
from googletrans import Translator


TOKEN = "8678981844:AAHjTGAA8eEC3zTuBxo7T0vazt6c_XAZ_j4"
tarjima = Translator()
dp = Dispatcher()

API_Key = "5796872f7a1038c6cbf7c65f"
currency = 'USD'
url = f"https://v6.exchangerate-api.com/v6/{API_Key}/pair/{currency}/UZS"

@dp.message(Command("kurs"))
async def command_kurs_handler(message: Message) -> None:
    async with aiohttp.ClientSession() as session:
        async with session.get(url) as response:
            data = await response.json()
            dollar = data["conversion_rate"]
            await message.answer(f"💵 1 AQSH dollari bugungi kunda: {dollar} so'mga baholanmoqda")

@dp.message()
async def command_help_handler(message: Message) -> None:
    javob = await tarjima.translate(message.text, src="uz", dest="en")
    await message.answer(javob.text)

async def main() -> None:
    bot = Bot(token=TOKEN)
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())