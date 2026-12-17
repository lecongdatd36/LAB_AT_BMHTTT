import asyncio
from getpass import getpass
from telegram import Bot
from telegram.error import TelegramError


async def main():
    token = getpass("Bot token (hidden): ").strip()

    try:
        chat_id = int(getpass("Chat ID (hidden): ").strip())
    except ValueError:
        print("Chat ID phai la so")
        return

    try:
        async with Bot(token=token) as bot:
            text = "Lab 6 | Tin nhan thu nghiem"
            await bot.send_message(chat_id=chat_id, text=text)
            print("Sent:", text)

    except TelegramError as error:
        print("[LOI]", type(error).__name__)


if __name__ == "__main__":
    asyncio.run(main())