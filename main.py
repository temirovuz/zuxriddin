# Telegram bot handler faylining boshida
from aiogram import Router, F
from aiogram.types import Message
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from typing import Optional

# Hisoblash funksiyasini import qilish
from lightning_protection import calculate_lightning_protection, format_result_for_telegram

router = Router()


class LightningProtectionStates(StatesGroup):
    """Chaqmoqdan himoya hisoblash holatlari mashinasi."""
    waiting_for_S = State()     # Kenglikni kutish holati
    waiting_for_L = State()     # Uzunlikni kutish holati
    waiting_for_hx = State()    # Balandlikni kutish holati
    waiting_for_n = State()     # Zarbalar zichligini kutish holati


@router.message(Command("start"))
async def cmd_chaqmoq(message: Message, state: FSMContext):
    """Chaqmoqdan himoya hisobini boshlash."""
    await message.answer(
        "⚡ *Chaqmoqdan Himoya Hisobi*\n\n"
        "Bino kengligini (S) metrlarda kiriting:",
        parse_mode="Markdown"
    )
    await state.set_state(LightningProtectionStates.waiting_for_S)


@router.message(LightningProtectionStates.waiting_for_S, F.text)
async def process_S(message: Message, state: FSMContext):
    """Bino kengligini qayta ishlash."""
    try:
        # Sonni o'qish va vergulni nuqtaga almashtirish
        S = float(message.text.replace(',', '.'))
        
        # Musbat sonligini tekshirish
        if S <= 0:
            await message.answer("❌ Kenglik musbat son bo'lishi kerak. Qayta urinib ko'ring:")
            return
        
        # Ma'lumotni saqlash va keyingi qadamga o'tish
        await state.update_data(S=S)
        await message.answer("Bino uzunligini (L) metrlarda kiriting:")
        await state.set_state(LightningProtectionStates.waiting_for_L)
    except ValueError:
        await message.answer("❌ Iltimos, raqam kiriting. Qayta urinib ko'ring:")


@router.message(LightningProtectionStates.waiting_for_L, F.text)
async def process_L(message: Message, state: FSMContext):
    """Bino uzunligini qayta ishlash."""
    try:
        L = float(message.text.replace(',', '.'))
        
        if L <= 0:
            await message.answer("❌ Uzunlik musbat son bo'lishi kerak. Qayta urinib ko'ring:")
            return
        
        await state.update_data(L=L)
        await message.answer("Bino balandligini (hx) metrlarda kiriting:")
        await state.set_state(LightningProtectionStates.waiting_for_hx)
    except ValueError:
        await message.answer("❌ Iltimos, raqam kiriting. Qayta urinib ko'ring:")


@router.message(LightningProtectionStates.waiting_for_hx, F.text)
async def process_hx(message: Message, state: FSMContext):
    """Bino balandligini qayta ishlash."""
    try:
        hx = float(message.text.replace(',', '.'))
        
        if hx <= 0:
            await message.answer("❌ Balandlik musbat son bo'lishi kerak. Qayta urinib ko'ring:")
            return
        
        await state.update_data(hx=hx)
        await message.answer("Chaqmoq zarbalari zichligini (n) zarba/km²/yil kiriting:")
        await state.set_state(LightningProtectionStates.waiting_for_n)
    except ValueError:
        await message.answer("❌ Iltimos, raqam kiriting. Qayta urinib ko'ring:")


@router.message(LightningProtectionStates.waiting_for_n, F.text)
async def process_n(message: Message, state: FSMContext):
    """Chaqmoq zarbalari zichligini qayta ishlash va hisoblash."""
    try:
        n = float(message.text.replace(',', '.'))
        
        if n <= 0:
            await message.answer("❌ Zarbalar zichligi musbat son bo'lishi kerak. Qayta urinib ko'ring:")
            return
        
        # Barcha saqlangan ma'lumotlarni olish
        data = await state.get_data()
        
        # Hisoblashni amalga oshirish
        result = calculate_lightning_protection(
            S=data['S'],
            L=data['L'],
            hx=data['hx'],
            n=n
        )
        
        # Natijalarni formatlash va yuborish
        response = format_result_for_telegram(result)
        await message.answer(response, parse_mode="Markdown")
        
        # Holatni tozalash
        await state.clear()
        
    except ValueError:
        await message.answer("❌ Iltimos, raqam kiriting. Qayta urinib ko'ring:")