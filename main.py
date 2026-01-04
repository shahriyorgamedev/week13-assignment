import asyncio, logging
from aiogram import Bot, Dispatcher,F
from aiogram.filters import CommandStart,Command
from aiogram.types import Message,CallbackQuery
from aiogram.types import Message
from aiogram.types import InlineKeyboardButton,InlineKeyboardMarkup
import random
import requests


# BUTTON
menu = InlineKeyboardMarkup(
    inline_keyboard= [
        [InlineKeyboardButton(text='All animals',callback_data='all')],
        [InlineKeyboardButton(text='Fox 🦊',callback_data='fox')],
        [InlineKeyboardButton(text='Cat 😺',callback_data='cat')],
        [InlineKeyboardButton(text='Dog 🐶',callback_data='dog')]
    ]
)

# RANDOM ANIMALS
def randomizer_fox():
    id = random.randint(1,124)
    photo = f'https://randomfox.ca/images/{id}.jpg'
    return photo

def randomizer_cat():
    photo = requests.get("https://loremflickr.com/800/600/cat").url
    return photo

def randomizer_dog():
    photo = requests.get("https://loremflickr.com/800/600/dog").url
    return photo

def randomizer():
    photo = requests.get("https://loremflickr.com/320/240/animal").url
    return photo
    
wellcome = 'https://www.csaimages.com/pix/CO81/3/C724013_WP.JPG'


# BOT SETTINGS
ADDMIN = "1087769139"
TOKEN = "8498403810:AAHeLqjP3GPAHf3nTCHEEkDhw_a1wS1jd2w"
dp = Dispatcher()
bot = Bot(TOKEN)
logging.basicConfig(level=logging.INFO)



@dp.message(CommandStart())
async def Start(message: Message):
    await message.answer("Stop the Bot")
    await message.answer_photo(photo=wellcome,reply_markup=menu)
    await bot.send_message(chat_id=ADDMIN,text='Bot Started')
    id = message.from_user.id


@dp.message(F.text.startswith('/fox'))
async def Goo(message: Message):
    await message.answer_photo(photo=randomizer_fox(),reply_markup=menu)

    
@dp.callback_query(F.data == 'all')
async def Menu(call: CallbackQuery):
    await call.message.answer_photo(photo=randomizer(),reply_markup=menu)

@dp.callback_query(F.data == 'fox')
async def Menu(call: CallbackQuery):
    await call.message.answer_photo(photo=randomizer_fox(),reply_markup=menu)

@dp.callback_query(F.data == 'cat')
async def Menu(call: CallbackQuery):
    await call.message.answer_photo(photo=randomizer_cat(),reply_markup=menu)

@dp.callback_query(F.data == 'dog')
async def Menu(call: CallbackQuery):
    await call.message.answer_photo(photo=randomizer_dog(),reply_markup=menu)

@dp.message(F.text.startswith('/menu'))
async def Wiki(message: Message):
    await message.answer_photo(photo=wellcome,reply_markup=menu)

@dp.message(F.text)
async def INFO(message: Message):
    text = message.text
    await message.answer(text=text,reply_markup=menu)


# commant to start the bot
async def main():
    await dp.start_polling(bot)


if __name__ == '__main__':
    try:
        asyncio.run(main())
    except:
        print("An error accured")