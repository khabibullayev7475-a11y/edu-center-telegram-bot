from aiogram import Router
from aiogram.filters import Command
from aiogram.types import FSInputFile, Message

from config import Config
from database import get_leads_file_path

router = Router()


@router.message(Command("export"))
async def export_leads(message: Message, config: Config) -> None:
    if not message.from_user or message.from_user.id != config.admin_id:
        await message.answer("Bu buyruq faqat administrator uchun.")
        return

    file_path = get_leads_file_path()
    if not file_path or not file_path.exists():
        await message.answer("Hozircha saqlangan arizalar mavjud emas.")
        return

    document = FSInputFile(path=file_path, filename="leads.csv")
    await message.answer_document(
        document=document,
        caption="📊 Barcha arizalar ro‘yxati (CSV formatda, Excel’da ochiladi).",
    )