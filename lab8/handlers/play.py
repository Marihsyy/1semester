from aiogram import F, Router
from aiogram.filters import Command
from aiogram.types import CallbackQuery, Message

from game import add_tile, can_move, has_won, move, new_board
from keyboards import controls, new_game_only

router = Router(name="play")

games: dict[int, list[list[int]]] = {}


def render(board: list[list[int]]) -> str:
    lines = []
    for row in board:
        lines.append(" ".join(f"{cell if cell else '·':>4}" for cell in row))
    return "<pre>" + "\n".join(lines) + "</pre>"


@router.message(Command("new"))
async def cmd_new(message: Message):
    board = new_board()
    games[message.from_user.id] = board
    await message.answer(render(board), reply_markup=controls())


@router.callback_query(F.data == "game:new")
async def new_game(callback: CallbackQuery):
    board = new_board()
    games[callback.from_user.id] = board
    await callback.message.edit_text(render(board), reply_markup=controls())
    await callback.answer("Нова гра!")


@router.callback_query(F.data.startswith("move:"))
async def make_move(callback: CallbackQuery):
    user_id = callback.from_user.id
    board = games.get(user_id)

    if board is None:
        await callback.answer("Спочатку натисни /new", show_alert=True)
        return

    direction = callback.data.split(":", 1)[1]
    moved, changed = move(board, direction)

    if not changed:
        await callback.answer("Нема куди рухатись 🙂")
        return

    add_tile(moved)
    text = render(moved)

    if has_won(moved) and not has_won(board):
        text += "\n\n🎉 Ти зібрав 2048!"

    if not can_move(moved):
        games.pop(user_id, None)
        text += "\n\n💀 Ходів більше немає."
        await callback.message.edit_text(text, reply_markup=new_game_only())
    else:
        games[user_id] = moved
        await callback.message.edit_text(text, reply_markup=controls())

    await callback.answer()
