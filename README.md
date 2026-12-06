# Edu Center Telegram Bot (`aiogram 3.x`)

O‘quv markazlari uchun kurslar haqida ma’lumot beruvchi, potensial o‘quvchilardan ariza qabul qiluvchi va arizalarni boshqaruvchi Telegram bot.

## Asosiy funksiyalar
- **Kurslar va jadval:** Mavjud kurslar, davomiyligi, guruh vaqtlari hamda manzil haqida tezkor ma’lumot.
- **Bosqichma-bosqich ariza (FSM):** Ism-familiya, telefon raqam (kontakt tugmasi yoki qo‘lda kiritish) va kursni tanlash.
- **Admin xabarnomasi:** Yangi ariza tushishi bilan administratorga batafsil xabar yuborish.
- **CSV eksport:** Administrator uchun `/export` buyrug‘i orqali barcha arizalarni `leads.csv` formatida yuklab olish.

## Texnologiyalar
- **Python 3.10+**
- **aiogram 3.x** (Asynchronous Telegram Bot framework, FSM)
- **pandas** (`leads.csv` bilan ishlash)
- **python-dotenv** (konfiguratsiya boshqaruvi)

## Loyiha tuzilmasi
```text
edu_center_bot/
├── bot.py
├── config.py
├── keyboards.py
├── states.py
├── database.py
├── requirements.txt
├── .gitignore
└── handlers/
    ├── __init__.py
    ├── user.py
    └── admin.py