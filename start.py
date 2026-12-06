"""Start and help commands."""

from aiogram import Router
from aiogram.filters import Command
from aiogram.types import Message

router = Router()


@router.message(Command("start"))
async def start_handler(message: Message) -> None:
    await message.answer(
        "Привет! Я GymTrack, твой трекер тренировок. 💪\\n\\n"
        "Сохраняю тренировки и показываю историю.\\n"
        "Добавить запись: /workout Жим лёжа — 60 кг, 3×8\\n"
        "История: /history\\nПомощь: /help"
    )


@router.message(Command("help"))
async def help_handler(message: Message) -> None:
    await message.answer(
        "Команды GymTrack:\\n\\n"
        "/workout описание — сохранить тренировку\\n"
        "/history — последние 10 записей\\n"
        "/help — список команд\\n\\n"
        "Пример:\\n/workout Приседания — 80 кг, 3×10"
    )
