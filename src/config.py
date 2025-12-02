import os
from dotenv import load_dotenv

load_dotenv()

BINANCE_API_KEY = os.getenv("BINANCE_API_KEY")
BINANCE_API_SECRET = os.getenv("BINANCE_API_SECRET")

# USDT-M Futures Testnet base URL (Binance testnet)
FUTURES_TESTNET_URL = "https://testnet.binancefuture.com"

DEFAULT_SYMBOL = "BTCUSDT"
VALID_SIDES = ("BUY", "SELL")
VALID_ORDER_TYPES = ("MARKET", "LIMIT", "STOP_LIMIT")  # STOP_LIMIT = bonus
