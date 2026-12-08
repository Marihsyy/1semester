from aiogram.types import InlineKeyboardMarkup
from aiogram.utils.keyboard import InlineKeyboardBuilder


def play_button() -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    builder.button(text="▶️ Грати", callback_data="game:new")
    return builder.as_markup()


def controls() -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    builder.button(text="⬅️", callback_data="move:left")
    builder.button(text="⬆️", callback_data="move:up")
    builder.button(text="⬇️", callback_data="move:down")
    builder.button(text="➡️", callback_data="move:right")
    builder.button(text="🔄 Нова гра", callback_data="game:new")
    builder.adjust(4, 1)
    return builder.as_markup()


def new_game_only() -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    builder.button(text="🔄 Нова гра", callback_data="game:new")
    return builder.as_markup()
