import asyncio
import base64
from aiogram import Bot, Dispatcher, types
from aiogram.filters import CommandStart
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton
from config import BOT_TOKEN
from kandinsky import generate_image

bot = Bot(BOT_TOKEN)
dp = Dispatcher()

menu = ReplyKeyboardMarkup(
    keyboard=[[KeyboardButton(text="🎨 Сгенерировать изображение")]],
    resize_keyboard=True
)

@dp.message(CommandStart())
async def start(message: types.Message):
    await message.answer(
        "Привет! Я бот для генерации изображений ✨",
        reply_markup=menu
    )

@dp.message(lambda m: m.text == "🎨 Сгенерировать изображение")
async def ask_prompt(message: types.Message):
    await message.answer("Напиши, что ты хочешь сгенерировать 🖼️")

@dp.message()
async def generate(message: types.Message):
    await message.answer("⏳ Генерирую изображение...")
    image_base64 = await generate_image(message.text)

    if not image_base64:
        await message.answer("❌ Ошибка генерации")
        return

    image_bytes = base64.b64decode(image_base64)
    await message.answer_photo(
        types.BufferedInputFile(image_bytes, filename="image.png")
    )

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
