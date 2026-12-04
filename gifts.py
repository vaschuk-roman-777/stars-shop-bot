from aiogram import Router, F
from aiogram.filters import Command
from aiogram.types import Message, CallbackQuery
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from config import (
    GIFT_HEART_UAH, GIFT_BEAR_UAH, GIFT_PRESENT_UAH,
    GIFT_ROSE_UAH, GIFT_CAKE_UAH, GIFT_BOUQUET_UAH, GIFT_ROCKET_UAH,
    GIFT_CUP_UAH, GIFT_RING_UAH, GIFT_DIAMOND_UAH, GIFT_CHAMPAGNE_UAH
)
from keyboards import gifts_packages_inline, custom_gift_manager_kb, gifts_selection_inline

router = Router()

class CustomGifts(StatesGroup):
    waiting_for_quantity = State()

# Словник тепер з фіксованою ціною в грн
GIFTS_UAH = {
    "💖 Серце": GIFT_HEART_UAH,
    "🧸 Ведмедик": GIFT_BEAR_UAH,
    "🎁 Подарунок": GIFT_PRESENT_UAH,
    "🌹 Троянда": GIFT_ROSE_UAH,
    "🎂 Торт": GIFT_CAKE_UAH,
    "💐 Букет": GIFT_BOUQUET_UAH,
    "🚀 Ракета": GIFT_ROCKET_UAH,
    "🏆 Кубок": GIFT_CUP_UAH,
    "💍 Кільце": GIFT_RING_UAH,
    "💎 Діамант": GIFT_DIAMOND_UAH,
    "🍾 Шампанське": GIFT_CHAMPAGNE_UAH
}

GIFTS_TEXT = (
    "🎁 **Каталог подарунків Telegram**\n\n"
    "💰 **Ціна:** вказана за 1 штуку.\n"
    "⚠️ **Мінімальне замовлення:** 1 штука.\n"
    "✨ Ви можете придбати будь-яку кількість.\n\n"
    "👇 *Оберіть потрібний подарунок нижче, щоб перейти до менеджера:*"
)

@router.message(Command("gifts"))
@router.message(F.text == "🎁 Подарунки")
async def show_gifts(message: Message, state: FSMContext):
    await state.clear()
    await message.answer(GIFTS_TEXT, reply_markup=gifts_packages_inline(), parse_mode="Markdown")

@router.callback_query(F.data == "btn_gifts")
async def inline_gifts(callback: CallbackQuery, state: FSMContext):
    await state.clear()
    await callback.message.answer(GIFTS_TEXT, reply_markup=gifts_packages_inline(), parse_mode="Markdown")
    await callback.answer()

# --- Логіка своєї кількості ---

@router.callback_query(F.data == "custom_gifts")
async def ask_custom_gift(callback: CallbackQuery, state: FSMContext):
    await state.clear()
    await callback.message.answer("Оберіть подарунок, який бажаєте замовити:", reply_markup=gifts_selection_inline())
    await callback.answer()

@router.callback_query(F.data.startswith("selgift_"))
async def ask_custom_quantity(callback: CallbackQuery, state: FSMContext):
    gift_name = callback.data.split("_", 1)[1]
    # Беремо фіксовану ціну в грн
    gift_price = GIFTS_UAH.get(gift_name, 0)
    
    await state.update_data(gift_name=gift_name, gift_price=gift_price)
    await state.set_state(CustomGifts.waiting_for_quantity)
    
    await callback.message.answer(f"Ви обрали: {gift_name}.\n\n✍️ Введіть бажану кількість числом (мінімум 1):")
    await callback.answer()

@router.message(CustomGifts.waiting_for_quantity)
async def process_custom_quantity(message: Message, state: FSMContext):
    if not message.text.isdigit():
        await message.answer("❌ Будь ласка, введіть ціле число (наприклад: 3).")
        return

    quantity = int(message.text)
    if quantity < 1:
        await message.answer("❌ Мінімальна кількість — 1 шт. Введіть число від 1.")
        return

    data = await state.get_data()
    gift_name = data.get("gift_name", "Подарунок")
    gift_price = data.get("gift_price", 0)
    await state.clear()

    # Ціна тепер просто множиться, без округлень
    price = gift_price * quantity

    text = (
        "🛒 **Персональний пакет**\n\n"
        "👇 *Натисніть кнопку нижче, щоб перейти до менеджера для оформлення:*"
    )
    await message.answer(text, reply_markup=custom_gift_manager_kb(gift_name, quantity, price), parse_mode="Markdown")