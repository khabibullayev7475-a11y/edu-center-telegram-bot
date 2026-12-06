from aiogram.fsm.state import State, StatesGroup


class ApplicationForm(StatesGroup):
    full_name = State()
    phone = State()
    course = State()