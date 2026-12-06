from aiogram import Router

from . import admin, user


def setup_routers() -> Router:
    root_router = Router()
    root_router.include_router(user.router)
    root_router.include_router(admin.router)
    return root_router