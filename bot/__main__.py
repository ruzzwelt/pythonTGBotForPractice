import asyncio
import logging
import sys
from aiogram import Bot, Dispatcher, F
from aiogram.types import Message
from bot.config_reader import get_config, BotConfig

dp = Dispatcher()

@dp.message(F.text)
async def on_any_text(message: Message):
    await message.answer("Hello!")

async def main():
    bot_config = get_config(model=BotConfig, root_key="bot")
    bot = Bot(bot_config.token.get_secret_value())
    await dp.start_polling(bot)

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, stream=sys.stdout)
    asyncio.run(main())