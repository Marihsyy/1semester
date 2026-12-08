from aiogram import Router
from aiogram.filters import Command, CommandStart
from aiogram.types import Message

from keyboards import play_button

router = Router(name="common")


@router.message(CommandStart())
async def cmd_start(message: Message):
    await message.answer(
        "🎮 <b>2048</b>\n\n"
        "Мета гри — зібрати плитку <b>2048</b>.\n"
        "Керуй стрілками під полем: рівні плитки зливаються.",
        reply_markup=play_button(),
    )


@router.message(Command("help"))
async def cmd_help(message: Message):
    await message.answer(
        "<b>Правила</b>\n"
        "• Після кожного ходу з'являється нова плитка 2 або 4.\n"
        "• Дві однакові плитки поруч зливаються в одну.\n"
        "• Гра закінчується, коли немає порожніх клітинок і ходів.\n\n"
        "<b>Команди</b>\n"
        "/new — нова гра\n"
        "/help — ця довідка",
        reply_markup=play_button(),
    )
