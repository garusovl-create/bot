import asyncio
from aiogram import Bot, Dispatcher
from config import BOT_TOKEN

async def main():
    bot = Bot(token=BOT_TOKEN)
    dp = Dispatcher()

    await bot.delete_webhook(drop_pending_updates=True)  # 🔥 ВОТ ЭТО

    from handlers import start, menu, daily_task, progress
    dp.include_router(start.router)
    dp.include_router(menu.router)
    dp.include_router(daily_task.router)
    dp.include_router(progress.router)

    print("Bot started")
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
