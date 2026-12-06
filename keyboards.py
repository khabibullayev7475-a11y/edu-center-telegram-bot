from aiogram.types import (
    KeyboardButton,
    ReplyKeyboardMarkup,
    InlineKeyboardButton,
    InlineKeyboardMarkup,
)

COURSES = [
    "Python va Backend",
    "Frontend (HTML/CSS/JS)",
    "Ingliz tili (IELTS)",
    "Grafik dizayn",
]


def main_menu_kb() -> ReplyKeyboardMarkup:
    return ReplyKeyboardMarkup(
        keyboard=[
            [
                KeyboardButton(text="📚 Kurslar ro‘yxati"),
                KeyboardButton(text="💰 Narxlar va jadval"),
            ],
            [
                KeyboardButton(text="📝 Kursga yozilish"),
                KeyboardButton(text="📍 Manzil va aloqa"),
            ],
        ],
        resize_keyboard=True,
    )


def phone_request_kb() -> ReplyKeyboardMarkup:
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="📱 Telefon raqamni yuborish", request_contact=True)],
            [KeyboardButton(text="❌ Bekor qilish")],
        ],
        resize_keyboard=True,
        one_time_keyboard=True,
    )


def cancel_kb() -> ReplyKeyboardMarkup:
    return ReplyKeyboardMarkup(
        keyboard=[[KeyboardButton(text="❌ Bekor qilish")]],
        resize_keyboard=True,
    )


def courses_inline_kb() -> InlineKeyboardMarkup:
    rows = [
        [InlineKeyboardButton(text=course, callback_data=f"course:{idx}")]
        for idx, course in enumerate(COURSES)
    ]
    return InlineKeyboardMarkup(inline_keyboard=rows)