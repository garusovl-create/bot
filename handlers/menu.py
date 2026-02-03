from aiogram import Router, F
from aiogram.types import CallbackQuery
from keyboards.common import main_menu
from db.database import upsert_user

router = Router()

@router.callback_query(F.data.startswith("lang_"))
async def set_language(cb: CallbackQuery):
    lang = cb.data.split("_")[1]
    upsert_user(cb.from_user.id, lang)
    await cb.message.answer("Язык сохранён ✅", reply_markup=main_menu())
    await cb.answer()
