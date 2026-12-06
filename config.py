import os
from dataclasses import dataclass
from dotenv import load_dotenv

load_dotenv()


@dataclass
class Config:
    bot_token: str
    admin_id: int


def load_config() -> Config:
    token = os.getenv("BOT_TOKEN", "").strip()
    admin_raw = os.getenv("ADMIN_ID", "").strip()

    if not token:
        raise ValueError("BOT_TOKEN .env faylida ko‘rsatilmagan.")
    if not admin_raw.isdigit():
        raise ValueError("ADMIN_ID faqat raqamlardan iborat bo‘lishi kerak.")

    return Config(
        bot_token=token,
        admin_id=int(admin_raw),
    )