import asyncio
import logging
from aiogram import Bot, Dispatcher, BaseMiddleware
from aiogram.types import Message, BotCommand
from config import BOT_TOKEN
import handlers

logging.basicConfig(level=logging.INFO)

# Перехоплювач для логування
class UserLoggerMiddleware(BaseMiddleware):
    async def __call__(self, handler, event, data):
        if isinstance(event, Message) and event.from_user:
            user = event.from_user
            name = user.first_name
            username = f"@{user.username}" if user.username else "немає_ніку"
            text = event.text if event.text else "[не текст]"
            
            # Виводимо в консоль: ID, Ім'я, Нік та текст
            print(f"ID: {user.id} | {name} ({username}) написав: {text}")
            
        return await handler(event, data)

# Функція для створення меню команд
async def set_commands(bot: Bot):
    commands = [
        BotCommand(command="start", description="🏠 Головне меню"),
        BotCommand(command="stars", description="⭐ Зірки"),
        BotCommand(command="gifts", description="🎁 Подарунки"),
        BotCommand(command="reviews", description="⭐ Відгуки"),
        BotCommand(command="manager", description="💬 Менеджер"),
    ]
    await bot.set_my_commands(commands)

async def main():
    bot = Bot(token=BOT_TOKEN)
    dp = Dispatcher()

    # Підключаємо перехоплювач логів
    dp.message.outer_middleware(UserLoggerMiddleware())
    
    # Реєструємо створення команд при запуску
    dp.startup.register(set_commands)

    dp.include_router(handlers.router)

    print("Бот запускається...")
    await bot.delete_webhook(drop_pending_updates=True)
    await dp.start_polling(bot)

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("Бот зупинений.")