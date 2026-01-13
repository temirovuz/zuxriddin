import logging
import asyncio

from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode

from main import router




async def startup(bot: Bot):
    await bot.send_message(chat_id=6357730441, text="*Bot ishga tushdi✅*")


async def shutdown(bot: Bot):
    await bot.send_message(chat_id=6357730441, text="*Bot ishdan toxtadi🛑*")


async def main():
    bot = Bot(token="",
              default=DefaultBotProperties(parse_mode=ParseMode.MARKDOWN))
    dp = Dispatcher()
    dp.startup.register(startup)
    dp.shutdown.register(shutdown)
    dp.include_router(router)
    try:
        await dp.start_polling(bot)
    finally:
        pass


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    asyncio.run(main())