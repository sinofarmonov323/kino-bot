from aiogram import Bot, Dispatcher, types, F
from aiogram.filters import CommandStart, and_f, or_f
from aiogram.fsm.state import State, StatesGroup
from aiogram.fsm.context import FSMContext
from database import Database
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardButton, InlineKeyboardMarkup
import asyncio
import logging

dp = Dispatcher()


def admin_panel():
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="Statistika")],
            [KeyboardButton(text="Kino qo'shish")],
            [KeyboardButton(text="Mavjud kodlarni ko'rish")],
            [KeyboardButton(text="Majburiy kanal qo'shish")]
        ], resize_keyboard=True
    )

def buttons_to_channels(buttons: dict[str, list[str]]):
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text=button['text'], url=button['url'])] for button in buttons
        ]
    )

db = Database()

movie = {'file_id': None, 'file_size': None}
channel_mode = False

@dp.message(CommandStart())
async def on_start(message: types.Message):
    db.add_user(message.from_user.id, message.from_user.full_name)
    # unsubbed_channels = []
    # for channel in db.get_channels():
        # member = await bot.get_chat_member(channel, message.from_user.id)
        # if member.status == "left":
            # unsubbed_channels.append(channel)
    # message.answer("Kanallarga obuna bo'ling", reply_markup=buttons_to_channels(unsubbed_channels))
    await message.answer(f"Salom {message.from_user.full_name}! Botga xush kelibsiz!")

@dp.message(and_f(F.text == "/admin", F.from_user.id.in_(db.get_admins_ids())))
async def open_admin_panel(message: types.Message):
    await message.answer("admin panel", reply_markup=admin_panel())

@dp.message(and_f(or_f(F.text, F.video), F.from_user.id.in_(db.get_admins_ids())))
async def control_admin_panel(message: types.Message):
    global movie, channel_mode
    if message.content_type == "text":
        # if channel_mode == True:
            # text = message.text.split("\n\n\n")[0]
            # details = message.text.split("\n\n\n")[1]
        if message.text.isdigit():
            if movie['file_id'] != None:
                db.add_movie(message.text, movie['file_id'], movie['file_size'])
                await message.answer("Kino qo'shildi.")
                movie['file_id'] = None
                movie['file_size'] = None
            else:
                if db.get_movie(int(message.text)):
                    movie = db.get_movie(int(message.text))
                    await message.answer_video(movie['file_id'], caption=f"File size: {movie['file_size']}")
                else:
                    await message.answer("kino topilmadi.")
        elif message.text == "Kino qo'shish":
            await message.answer("Kino jo'nating")
        elif message.text == "Statistika":
            users_count = db.get_users_count()
            await message.answer(f"Foydalanuvchilar soni: {users_count}")
        elif message.text == "Mavjud kodlarni ko'rish":
            await message.answer("Mavjud kodlar: " + ", ".join(str(code) for code in db.get_movies_codes()))
        # elif message.text == "Majburiy kanal qo'shish":
            # await message.answer("Kanallarni shu ko'rinishda yuboring\nMATNINGIZ\n\n\nKANAL_LINKI,TUGMA_UCHUN_MATN\nIKKINCHI_KANAL_LINKI,IKKINCHI_TUGMA_UCHUN_MATN")
            # channel_mode = True
    elif message.content_type == "video":
        if message.caption:
            db.add_movie(message.caption, message.video.file_id, message.video.file_size)
            await message.answer("Kino qo'shildi.")
            movie['file_id'] = None
            movie['file_size'] = None
        else:
            movie['file_id'] = message.video.file_id
            movie['file_size'] = message.video.file_size
            await message.answer("Kino uchun kod yuboring.")

@dp.message()
async def on_message(message: types.Message):
    if message.text.isdigit():
        if db.get_movie(int(message.text)):
            findmovie = db.get_movie(int(message.text))
            await message.answer_video(findmovie['file_id'], caption=f"File size: {findmovie['file_size']}")
        else:
            await message.answer("kino topilmadi.")


async def main():
    bot = Bot("8380176186:AAEIwWxHeYmpkdtTUjYy5UzEuKlbYpSo2UM")
    await dp.start_polling(bot)


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    asyncio.run(main())
