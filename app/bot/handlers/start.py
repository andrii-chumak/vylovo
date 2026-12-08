from aiogram import Router
from aiogram.filters import Command
from aiogram.types import Message

from app.bot.texts import get_welcome_text

start_router = Router()


@start_router.message(Command("start"))
async def start_handler(message: Message) -> None:
    name = message.from_user.first_name if message.from_user else "друже"
    await message.answer(get_welcome_text(name))
