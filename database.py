from datetime import datetime
from pathlib import Path
import pandas as pd

LEADS_FILE = Path("leads.csv")
COLUMNS = [
    "created_at",
    "user_id",
    "username",
    "full_name",
    "phone",
    "course",
]


def init_storage() -> None:
    if not LEADS_FILE.exists():
        df = pd.DataFrame(columns=COLUMNS)
        df.to_csv(LEADS_FILE, index=False, encoding="utf-8-sig")


def save_lead(
    user_id: int,
    username: str | None,
    full_name: str,
    phone: str,
    course: str,
) -> None:
    init_storage()
    row = {
        "created_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "user_id": user_id,
        "username": f"@{username}" if username else "yo‘q",
        "full_name": full_name.strip(),
        "phone": phone.strip(),
        "course": course.strip(),
    }
    df = pd.DataFrame([row], columns=COLUMNS)
    df.to_csv(
        LEADS_FILE,
        mode="a",
        header=False,
        index=False,
        encoding="utf-8-sig",
    )


def get_leads_file_path() -> Path | None:
    init_storage()
    if LEADS_FILE.stat().st_size == 0:
        return None
    return LEADS_FILE