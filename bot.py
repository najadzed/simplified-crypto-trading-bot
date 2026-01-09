from binance import Client
from binance.exceptions import BinanceAPIException
from logger import logger

# 🔁 Toggle this
USE_MOCK = True   # Set to False if real testnet API works

class BasicBot:
    def __init__(self, api_key, api_secret):
        self.client = Client(api_key, api_secret)
        # Binance Futures Testnet URL
        self.client.FUTURES_URL = "https://testnet.binancefuture.com"

    def place_market_order(self, symbol, side, quantity):
        if USE_MOCK:
            logger.info(f"[MOCK] MARKET {side} {quantity} {symbol}")
            return {
                "orderId": 10001,
                "status": "FILLED",
                "symbol": symbol,
                "side": side,
                "type": "MARKET"
            }

        try:
            logger.info(f"Placing MARKET order: {side} {quantity} {symbol}")
            order = self.client.futures_create_order(
                symbol=symbol,
                side=side,
                type="MARKET",
                quantity=quantity
            )
            logger.info(f"Order response: {order}")
            return order

        except BinanceAPIException as e:
            logger.error(f"API Error: {e.message}")
            print("API Error:", e.message)
            return None

    def place_limit_order(self, symbol, side, quantity, price):
        if USE_MOCK:
            logger.info(f"[MOCK] LIMIT {side} {quantity} {symbol} @ {price}")
            return {
                "orderId": 10002,
                "status": "NEW",
                "symbol": symbol,
                "side": side,
                "type": "LIMIT",
                "price": price
            }

        try:
            logger.info(f"Placing LIMIT order: {side} {quantity} {symbol} @ {price}")
            order = self.client.futures_create_order(
                symbol=symbol,
                side=side,
                type="LIMIT",
                timeInForce="GTC",
                quantity=quantity,
                price=price
            )
            logger.info(f"Order response: {order}")
            return order

        except BinanceAPIException as e:
            logger.error(f"API Error: {e.message}")
            print("API Error:", e.message)
            return None
