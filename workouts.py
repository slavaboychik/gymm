"""Workout logging and history commands."""

from aiogram import Router
from aiogram.filters import Command, CommandObject
from aiogram.types import Message

from app.database import WorkoutDatabase

router = Router()


def get_database(message: Message) -> WorkoutDatabase:
    return message.bot.workflow_data["database"]


@router.message(Command("workout"))
async def add_workout_handler(message: Message, command: CommandObject) -> None:
    description = (command.args or "").strip()
    if not description:
        await message.answer(
            "Напиши описание после команды. Например:\\n"
            "/workout Жим лёжа — 60 кг, 3×8"
        )
        return

    if message.from_user is None:
        return

    await get_database(message).add_workout(message.from_user.id, description)
    await message.answer(f"Тренировка сохранена. 💪\\n\\n{description}")


@router.message(Command("history"))
async def history_handler(message: Message) -> None:
    if message.from_user is None:
        return

    workouts = await get_database(message).get_recent_workouts(message.from_user.id)
    if not workouts:
        await message.answer("Записей пока нет. Сохрани первую командой /workout.")
        return

    lines = ["Последние тренировки:"]
    for description, created_at in workouts:
        lines.append(f"• {description} ({created_at})")
    await message.answer("\\n".join(lines))
