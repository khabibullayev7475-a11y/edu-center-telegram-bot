import re
from aiogram import F, Router
from aiogram.filters import CommandStart
from aiogram.fsm.context import FSMContext
from aiogram.types import CallbackQuery, Message

from config import Config
from database import save_lead
from keyboards import (
    COURSES,
    cancel_kb,
    courses_inline_kb,
    main_menu_kb,
    phone_request_kb,
)
from states import ApplicationForm

router = Router()


def is_valid_phone(raw: str) -> bool:
    digits = re.sub(r"\D", "", raw)
    return 9 <= len(digits) <= 15


@router.message(CommandStart())
async def cmd_start(message: Message, state: FSMContext) -> None:
    await state.clear()
    await message.answer(
        "Assalomu alaykum! O‘quv markazining rasmiy botiga xush kelibsiz.\n\n"
        "Kerakli bo‘limni pastdagi menyudan tanlang:",
        reply_markup=main_menu_kb(),
    )


@router.message(F.text == "📚 Kurslar ro‘yxati")
async def show_courses(message: Message) -> None:
    text = (
        "<b>Bizdagi asosiy kurslar:</b>\n\n"
        "• <b>Python va Backend</b> — 5 oy (haftada 3 kun)\n"
        "• <b>Frontend (HTML/CSS/JS)</b> — 4 oy (haftada 3 kun)\n"
        "• <b>Ingliz tili (IELTS)</b> — 6 oy (haftada 3 kun)\n"
        "• <b>Grafik dizayn</b> — 3 oy (haftada 3 kun)\n\n"
        "Ro‘yxatdan o‘tish uchun <b>«📝 Kursga yozilish»</b> tugmasini bosing."
    )
    await message.answer(text, parse_mode="HTML", reply_markup=main_menu_kb())


@router.message(F.text == "💰 Narxlar va jadval")
async def show_pricing(message: Message) -> None:
    text = (
        "<b>Taxminiy oylik to‘lov va guruhlar jadvali:</b>\n\n"
        "• Ertalabki guruh: 09:00 – 11:00\n"
        "• Kunduzgi guruh: 14:00 – 16:00\n"
        "• Kechki guruh: 18:30 – 20:30\n\n"
        "Barcha kurslar uchun birinchi sinov darsi <b>bepul</b>.\n"
        "Aniq narx va bo‘sh o‘rinlar bo‘yicha ariza qoldiring — menejer bog‘lanadi."
    )
    await message.answer(text, parse_mode="HTML", reply_markup=main_menu_kb())


@router.message(F.text == "📍 Manzil va aloqa")
async def show_contacts(message: Message) -> None:
    text = (
        "<b>Manzil va bog‘lanish:</b>\n\n"
        "📍 Manzil: Toshkent sh., Chilonzor tumani, Bunyodkor shoh ko‘chasi, 12-uy\n"
        "📞 Telefon: +998 90 123 45 67\n"
        "🕒 Ish vaqti: Dushanba – Shanba, 09:00 – 20:00"
    )
    await message.answer(text, parse_mode="HTML", reply_markup=main_menu_kb())


@router.message(F.text == "❌ Bekor qilish")
async def cancel_application(message: Message, state: FSMContext) -> None:
    current_state = await state.get_state()
    if current_state is None:
        await message.answer("Asosiy menyu:", reply_markup=main_menu_kb())
        return

    await state.clear()
    await message.answer(
        "Ariza topshirish bekor qilindi.",
        reply_markup=main_menu_kb(),
    )


@router.message(F.text == "📝 Kursga yozilish")
async def start_application(message: Message, state: FSMContext) -> None:
    await state.set_state(ApplicationForm.full_name)
    await message.answer(
        "Ism va familiyangizni kiriting (masalan: <i>Azizbek Karimov</i>):",
        parse_mode="HTML",
        reply_markup=cancel_kb(),
    )


@router.message(ApplicationForm.full_name)
async def process_full_name(message: Message, state: FSMContext) -> None:
    full_name = (message.text or "").strip()
    if len(full_name) < 2:
        await message.answer(
            "Iltimos, ism-familiyangizni to‘g‘ri kiriting (kamida 2 ta belgi):"
        )
        return

    await state.update_data(full_name=full_name)
    await state.set_state(ApplicationForm.phone)
    await message.answer(
        "Bog‘lanish uchun telefon raqamingizni yuboring yoki pastdagi tugmani bosing:",
        reply_markup=phone_request_kb(),
    )


@router.message(ApplicationForm.phone)
async def process_phone(message: Message, state: FSMContext) -> None:
    phone: str | None = None

    if message.contact and message.contact.phone_number:
        phone = message.contact.phone_number
    elif message.text and is_valid_phone(message.text):
        phone = message.text.strip()

    if not phone:
        await message.answer(
            "Telefon raqam noto‘g‘ri kiritildi. Masalan, <code>+998901234567</code> "
            "ko‘rinishida yozing yoki <b>«📱 Telefon raqamni yuborish»</b> tugmasini bosing.",
            parse_mode="HTML",
            reply_markup=phone_request_kb(),
        )
        return

    await state.update_data(phone=phone)
    await state.set_state(ApplicationForm.course)
    await message.answer(
        "Qiziqtirgan kursni tanlang:",
        reply_markup=courses_inline_kb(),
    )


@router.callback_query(ApplicationForm.course, F.data.startswith("course:"))
async def process_course(
    callback: CallbackQuery,
    state: FSMContext,
    config: Config,
) -> None:
    if not callback.message or not callback.data:
        await callback.answer()
        return

    try:
        idx = int(callback.data.split(":", 1)[1])
        selected_course = COURSES[idx]
    except (ValueError, IndexError):
        await callback.answer("Noto‘g‘ri tanlov.", show_alert=True)
        return

    data = await state.get_data()
    full_name: str = data.get("full_name", "Noma’lum")
    phone: str = data.get("phone", "Ko‘rsatilmagan")
    user = callback.from_user

    save_lead(
        user_id=user.id,
        username=user.username,
        full_name=full_name,
        phone=phone,
        course=selected_course,
    )
    await state.clear()

    await callback.message.edit_text(
        f"✅ Arizangiz qabul qilindi!\n\n"
        f"• <b>Ism-familiya:</b> {full_name}\n"
        f"• <b>Telefon:</b> {phone}\n"
        f"• <b>Kurs:</b> {selected_course}\n\n"
        f"Menejerimiz tez orada siz bilan bog‘lanadi.",
        parse_mode="HTML",
    )
    await callback.message.answer(
        "Asosiy menyu:",
        reply_markup=main_menu_kb(),
    )

    admin_text = (
        "🆕 <b>Yangi kurs arizasi!</b>\n\n"
        f"• <b>Ism-familiya:</b> {full_name}\n"
        f"• <b>Telefon:</b> {phone}\n"
        f"• <b>Kurs:</b> {selected_course}\n"
        f"• <b>Username:</b> @{user.username if user.username else 'yo‘q'}\n"
        f"• <b>User ID:</b> <code>{user.id}</code>"
    )
    try:
        await callback.bot.send_message(
            chat_id=config.admin_id,
            text=admin_text,
            parse_mode="HTML",
        )
    except Exception as exc:
        print(f"Adminga xabar yuborishda xatolik: {exc}")

    await callback.answer()