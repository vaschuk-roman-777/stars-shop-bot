from aiogram import Router, F
from aiogram.filters import Command
from aiogram.types import Message, CallbackQuery
from keyboards import manager_inline

router = Router()

MANAGER_TEXT = (
    "💬 **Зв'язок з менеджером**\n\n"
    "Якщо ви хочете придбати зірки чи подарунки, або у вас виникли будь-які запитання — "
    "напишіть нашому менеджеру!\n\n"
    "Він допоможе з вибором, надасть реквізити для оплати в гривнях "
    "та швидко видасть ваше замовлення.\n\n"
    "Натисніть кнопку нижче, щоб перейти в чат:"
)

@router.message(Command("manager"))
@router.message(F.text == "💬 Менеджер")
async def show_manager(message: Message):
    await message.answer(MANAGER_TEXT, reply_markup=manager_inline(), parse_mode="Markdown")

@router.callback_query(F.data == "btn_manager")
async def inline_manager(callback: CallbackQuery):
    await callback.message.answer(MANAGER_TEXT, reply_markup=manager_inline(), parse_mode="Markdown")
    await callback.answer()