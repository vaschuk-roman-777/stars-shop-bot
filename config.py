import os
from dotenv import load_dotenv

load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")

MANAGER_URL = os.getenv("MANAGER_URL")
REVIEWS_URL = os.getenv("REVIEWS_URL")

STAR_PRICE_UAH = float(os.getenv("STAR_PRICE_UAH"))

GIFT_HEART_UAH = int(os.getenv("GIFT_HEART_UAH"))
GIFT_BEAR_UAH = int(os.getenv("GIFT_BEAR_UAH"))
GIFT_PRESENT_UAH = int(os.getenv("GIFT_PRESENT_UAH"))
GIFT_ROSE_UAH = int(os.getenv("GIFT_ROSE_UAH"))
GIFT_CAKE_UAH = int(os.getenv("GIFT_CAKE_UAH"))
GIFT_BOUQUET_UAH = int(os.getenv("GIFT_BOUQUET_UAH"))
GIFT_ROCKET_UAH = int(os.getenv("GIFT_ROCKET_UAH"))
GIFT_CUP_UAH = int(os.getenv("GIFT_CUP_UAH"))
GIFT_RING_UAH = int(os.getenv("GIFT_RING_UAH"))
GIFT_DIAMOND_UAH = int(os.getenv("GIFT_DIAMOND_UAH"))
GIFT_CHAMPAGNE_UAH = int(os.getenv("GIFT_CHAMPAGNE_UAH"))