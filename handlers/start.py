from aiogram import Router, F
from aiogram.filters import CommandStart, Command
from aiogram.types import Message
from keyboards import main_menu_reply, start_inline

router = Router()

START_TEXT_1 = "👋 Вітаємо тебе!"

START_TEXT_2 = (
    "Радий бачити тебе в нашому магазині ⭐️\n\n"
    "Тут ти можеш швидко та зручно придбати Telegram Stars (зірки) за вигідними цінами.\n\n"
    "✨ Швидке поповнення\n"
    "💰 Приємні ціни\n"
    "🔒 Безпечна оплата\n\n"
    "Обирай потрібну кількість зірок, оформлюй замовлення та отримуй їх на свій акаунт!\n\n"
    "❤️ Дякуємо, що обираєш нас!"
)

@router.message(CommandStart())
@router.message(Command("menu"))
@router.message(F.text == "🏠 Головне меню")
async def cmd_start(message: Message):
    await message.answer(START_TEXT_1, reply_markup=main_menu_reply())
    
    await message.answer(START_TEXT_2, reply_markup=start_inline())