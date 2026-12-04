import math
from aiogram import Router, F
from aiogram.filters import Command
from aiogram.types import Message, CallbackQuery
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from config import STAR_PRICE_UAH
from keyboards import stars_packages_inline, custom_stars_manager_kb

router = Router()

class CustomStars(StatesGroup):
    waiting_for_amount = State()

STARS_TEXT = (
    "⭐ **Прайс-лист на Telegram Stars**\n\n"
    "💰 **Ціна:** 45 грн за кожні 50 зірок.\n"
    "⚠️ **Мінімальне замовлення:** 50 зірок.\n"
    "✨ Ви можете придбати будь-яку кількість.\n\n"
    "👇 *Оберіть потрібний пакет нижче, щоб перейти до менеджера:*"
)

@router.message(Command("stars"))
@router.message(F.text == "⭐ Зірки")
async def show_stars(message: Message, state: FSMContext):
    await state.clear()
    await message.answer(STARS_TEXT, reply_markup=stars_packages_inline(), parse_mode="Markdown")

@router.callback_query(F.data == "btn_stars")
async def inline_stars(callback: CallbackQuery, state: FSMContext):
    await state.clear()
    await callback.message.answer(STARS_TEXT, reply_markup=stars_packages_inline(), parse_mode="Markdown")
    await callback.answer()

# --- Логіка своєї кількості ---

@router.callback_query(F.data == "custom_stars")
async def ask_custom_amount(callback: CallbackQuery, state: FSMContext):
    await state.set_state(CustomStars.waiting_for_amount)
    await callback.message.answer("✍️ Введіть бажану кількість зірок числом (мінімум 50):")
    await callback.answer()

@router.message(CustomStars.waiting_for_amount)
async def process_custom_amount(message: Message, state: FSMContext):
    # Перевірка, чи це число
    if not message.text.isdigit():
        await message.answer("❌ Будь ласка, введіть ціле число (наприклад: 150).")
        return

    stars = int(message.text)

    # Перевірка на мінімум
    if stars < 50:
        await message.answer("❌ Мінімальна кількість — 50 зірок. Введіть число від 50.")
        return

    # Розрахунок ціни
    raw_price = stars * STAR_PRICE_UAH
    price = int(math.ceil(raw_price / 5) * 5)

    await state.clear()

    text = (
        "🛒 **Персональний пакет**\n\n"
        "👇 *Натисніть кнопку нижче, щоб перейти до менеджера для оформлення:*"
    )
    await message.answer(text, reply_markup=custom_stars_manager_kb(stars), parse_mode="Markdown")