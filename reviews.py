from aiogram import Router, F
from aiogram.filters import Command
from aiogram.types import Message
from keyboards import reviews_inline

router = Router()

@router.message(Command("reviews"))
@router.message(F.text == "⭐ Відгуки")
async def show_reviews(message: Message):
    text = (
        "⭐ **Відгуки наших покупців**\n\n"
        "Ми дуже цінуємо довіру наших клієнтів! У нас вже багато задоволених користувачів, "
        "які швидко отримали свої зірки та подарунки.\n\n"
        "Натисніть кнопку нижче, щоб перейти до нашого каналу та прочитати реальні відгуки."
    )
    await message.answer(text, reply_markup=reviews_inline(), parse_mode="Markdown")