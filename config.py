import os
from dotenv import load_dotenv

load_dotenv()

# API Settings
GAMMA_API_URL = "https://gamma-api.polymarket.com/markets"
CLOB_API_URL = "https://clob.polymarket.com/book"

# Telegram Settings
TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_API_TOKEN")
TELEGRAM_CHAT_ID = os.getenv("TELEGRAM_CHAT_ID")

# Market Scan Settings
MAX_DAYS_TO_EXPIRATION = 7  # Scan markets ending within N days
MIN_VOLUME_USDC = 1000      # API filter: Min cumulative volume

# Filter Criteria
MIN_PRICE = 0.90            # Min price to considered "High Probability" (0.90 = 90%)
MAX_PRICE = 0.97            # Max price to avoid "too good to be true" or efficient markets
MIN_LIQUIDITY_USDC = 500.0  # Min liquidity available within spread at best ask
MAX_SPREAD = 0.03           # Max spread (Ask - Bid) to ensure market efficiency
MIN_APY = 100.0              # Min Annualized Percentage Yield

# Tag allowlist (Name -> ID)
ALLOWED_TAGS = {
    "Politics": "2",
    "Economics": "225",
    "Crypto": "21",
    "Science": "74",
    "Fed": "159"
}

# Request Settings
SLEEP_BETWEEN_PAGES = 0.5   # Seconds (Optional feature if rate limits hit)
MAX_OFFSET = 1000           # Safety limit to stop infinite scanning
