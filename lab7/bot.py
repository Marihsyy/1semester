import os
from dotenv import load_dotenv
from telebot import TeleBot

load_dotenv()
BOT_TOKEN = os.getenv("BOT_TOKEN")
bot = TeleBot(BOT_TOKEN)


@bot.message_handler(commands=["start"])
def send_welcome(message):
    bot.send_message(
        message.chat.id,
        "Привіт! Я ехо-бот. Напиши мені будь-що, і я повторю це.",
    )


@bot.message_handler(content_types=["text"])
def echo(message):
    bot.send_message(message.chat.id, message.text)


if __name__ == "__main__":
    print("Ехо-бот запущений. Натисни Ctrl+C, щоб зупинити.")
    bot.infinity_polling()