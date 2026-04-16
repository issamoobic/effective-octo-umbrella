import asyncio
import logging

from aiogram import Bot, Dispatcher
from aiogram.client.session.aiohttp import AiohttpSession
from aiogram.exceptions import TelegramNetworkError
from aiogram.fsm.storage.memory import MemoryStorage

from config import BOT_TOKEN, TELEGRAM_PROXY
from database import init_db
from handlers import start, info, ai_chat, booking

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s"
)
log = logging.getLogger(__name__)


async def main():
    if not BOT_TOKEN:
        raise SystemExit("BOT_TOKEN не задан! Создайте файл .env (см. .env.example)")

    await init_db()
    log.info("База данных готова")

    session = AiohttpSession(proxy=TELEGRAM_PROXY)
    bot = Bot(token=BOT_TOKEN, session=session)
    dp = Dispatcher(storage=MemoryStorage())

    dp.include_router(start.router)
    dp.include_router(info.router)
    dp.include_router(booking.router)
    dp.include_router(ai_chat.router)

    log.info("Бот запускается...")
    while True:
        try:
            await dp.start_polling(bot)
            return
        except TelegramNetworkError as e:
            log.error("Нет связи с Telegram API (%s). Повтор через 5 секунд...", e)
            await asyncio.sleep(5)


if __name__ == "__main__":
    asyncio.run(main())
