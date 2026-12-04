from aiogram import Router
from . import manager, start, stars, gifts, reviews

router = Router()

router.include_router(start.router)
router.include_router(stars.router)
router.include_router(gifts.router)
router.include_router(reviews.router)
router.include_router(manager.router)