import math
from urllib.parse import quote

from aiogram.types import (
    ReplyKeyboardMarkup, 
    KeyboardButton, 
    InlineKeyboardMarkup, 
    InlineKeyboardButton
)
from aiogram.utils.keyboard import InlineKeyboardBuilder

from config import (
    MANAGER_URL, 
    REVIEWS_URL,
    STAR_PRICE_UAH, 
    GIFT_HEART_UAH, 
    GIFT_BEAR_UAH, 
    GIFT_PRESENT_UAH,
    GIFT_ROSE_UAH, 
    GIFT_CAKE_UAH, 
    GIFT_BOUQUET_UAH,
    GIFT_ROCKET_UAH, 
    GIFT_CUP_UAH, 
    GIFT_RING_UAH,
    GIFT_DIAMOND_UAH, 
    GIFT_CHAMPAGNE_UAH
)

# ==========================================
# ДОПОМІЖНІ ФУНКЦІЇ
# ==========================================

def calculate_price_uah(stars: int) -> int:
    """Рахує ціну в гривнях за певну кількість зірок та округлює до 5."""
    raw_price = stars * STAR_PRICE_UAH
    return int(math.ceil(raw_price / 5) * 5)

# ==========================================
# ГОЛОВНЕ МЕНЮ ТА НАВІГАЦІЯ
# ==========================================

def main_menu_reply():
    kb = ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="⭐ Зірки"), KeyboardButton(text="🎁 Подарунки")],
            [KeyboardButton(text="⭐ Відгуки"), KeyboardButton(text="💬 Менеджер")],
            [KeyboardButton(text="🏠 Головне меню")]
        ],
        resize_keyboard=True,
        is_persistent=True
    )
    return kb

def start_inline():
    kb = InlineKeyboardBuilder()
    kb.button(text="⭐ Зірки", callback_data="btn_stars")
    kb.button(text="🎁 Подарунки", callback_data="btn_gifts")
    kb.button(text="💬 Менеджер", callback_data="btn_manager")
    kb.adjust(2, 1)
    return kb.as_markup()

def manager_inline():
    kb = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="💬 Написати менеджеру", url=MANAGER_URL)]
    ])
    return kb

def reviews_inline():
    kb = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="📖 Читати всі відгуки", url=REVIEWS_URL)]
    ])
    return kb

# ==========================================
# ЗІРКИ (STARS)
# ==========================================

def stars_packages_inline():
    kb = InlineKeyboardBuilder()
    star_amounts = [50, 100, 150, 200, 250, 300, 350, 400, 450, 500]
    
    for stars in star_amounts:
        price = calculate_price_uah(stars)
        text = quote(f"Привіт! Хочу купити {stars} зірок.")
        url = f"{MANAGER_URL}?text={text}"
        kb.button(text=f"{stars} зірок — {price} грн", url=url)
        
    kb.button(text="✍️ Своя кількість", callback_data="custom_stars")
    kb.adjust(2, 2, 2, 2, 2, 1)
    return kb.as_markup()

def custom_stars_manager_kb(stars: int):
    price = calculate_price_uah(stars)
    text = quote(f"Привіт! Хочу купити {stars} зірок.")
    url = f"{MANAGER_URL}?text={text}"
    
    kb = InlineKeyboardBuilder()
    kb.button(text=f"{stars} зірок — {price} грн", url=url)
    kb.button(text="🔙 Вибрати інший пакет", callback_data="btn_stars")
    kb.adjust(1)
    return kb.as_markup()

# ==========================================
# ПОДАРУНКИ (GIFTS)
# ==========================================

def gifts_packages_inline():
    kb = InlineKeyboardBuilder()
    gifts = {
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
    
    for name, price in gifts.items():
        text = quote(f"Привіт! Хочу купити {name} (1 шт).")
        url = f"{MANAGER_URL}?text={text}"
        kb.button(text=f"{name} (1 шт) — {price} грн", url=url)
        
    kb.button(text="✍️ Своя кількість", callback_data="custom_gifts")
    kb.adjust(2, 2, 2, 2, 2, 1, 1)
    return kb.as_markup()

def gifts_selection_inline():
    kb = InlineKeyboardBuilder()
    gifts = [
        "💖 Серце", "🧸 Ведмедик", "🎁 Подарунок", "🌹 Троянда", 
        "🎂 Торт", "💐 Букет", "🚀 Ракета", "🏆 Кубок", 
        "💍 Кільце", "💎 Діамант", "🍾 Шампанське"
    ]
    for name in gifts:
        kb.button(text=name, callback_data=f"selgift_{name}")
    kb.button(text="🔙 Назад", callback_data="btn_gifts")
    kb.adjust(2, 2, 2, 2, 2, 1, 1)
    return kb.as_markup()

def custom_gift_manager_kb(gift_name: str, quantity: int, price: int):
    text = quote(f"Привіт! Хочу купити {gift_name} у кількості {quantity} шт.")
    url = f"{MANAGER_URL}?text={text}"
    
    kb = InlineKeyboardBuilder()
    kb.button(text=f"{gift_name} ({quantity} шт) — {price} грн", url=url)
    kb.button(text="🔙 Вибрати інший подарунок", callback_data="btn_gifts")
    kb.adjust(1)
    return kb.as_markup()