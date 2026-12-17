import asyncio
from getpass import getpass
from telegram import Bot
from telegram.error import TelegramError


async def main():
    token = getpass("Bot token (hidden): ").strip()

    try:
        async with Bot(token=token) as bot:
            me = await bot.get_me()
            print("Bot:", me.username)

            updates = await bot.get_updates(timeout=5)
            found = False

            for update in updates:
                message = update.message
                if not message or not message.text:
                    continue

                if message.chat.type != "private":
                    continue

                if message.text.strip() in ("/start", "/id"):
                    print("Type:", message.chat.type)
                    print("Chat ID:", message.chat.id)
                    found = True

            if not found:
                print("Chua thay /start. Hay gui lai /start.")

    except TelegramError as error:
        print("[LOI]", type(error).__name__)


if __name__ == "__main__":
    asyncio.run(main())