import logging
import time
from binance.client import Client
from binance.exceptions import BinanceAPIException, BinanceRequestException
from .config import BINANCE_API_KEY, BINANCE_API_SECRET, FUTURES_TESTNET_URL

logger = logging.getLogger(__name__)

class BinanceFuturesClient:
    def __init__(self):
        if not BINANCE_API_KEY or not BINANCE_API_SECRET:
            raise RuntimeError("API key/secret not set. Check your .env file.")
        
        # Initialize testnet client
        self.client = Client(BINANCE_API_KEY, BINANCE_API_SECRET, testnet=True)
        self.client.API_URL = FUTURES_TESTNET_URL

        # -----------------------------------------
        # FIX: TIMESTAMP OFFSET (solves error -1021)
        # -----------------------------------------
        server_time = self.client.get_server_time()['serverTime']
        local_time = int(time.time() * 1000)
        offset = server_time - local_time

        # Apply offset so python-binance auto-corrects timestamps
        self.client.timestamp_offset = offset

        logger.info(f"Server time: {server_time}, Local time: {local_time}, Offset applied: {offset}")
        logger.info("Initialized BinanceFuturesClient with testnet URL: %s", FUTURES_TESTNET_URL)

    # ================================
    # MARKET ORDER
    # ================================
    def place_market_order(self, symbol: str, side: str, quantity: float):
        try:
            logger.info("Placing MARKET order: symbol=%s side=%s qty=%s", symbol, side, quantity)
            order = self.client.futures_create_order(
                symbol=symbol,
                side=side,
                type="MARKET",
                quantity=quantity,
                recvWindow=60000  # IMPORTANT
            )
            logger.info("MARKET order response: %s", order)
            return order
        except (BinanceAPIException, BinanceRequestException) as e:
            logger.exception("Failed to place market order: %s", e)
            raise

    # ================================
    # LIMIT ORDER
    # ================================
    def place_limit_order(self, symbol: str, side: str, quantity: float, price: float, time_in_force="GTC"):
        try:
            logger.info(
                "Placing LIMIT order: symbol=%s side=%s qty=%s price=%s tif=%s",
                symbol, side, quantity, price, time_in_force
            )
            order = self.client.futures_create_order(
                symbol=symbol,
                side=side,
                type="LIMIT",
                timeInForce=time_in_force,
                quantity=quantity,
                price=str(price),
                recvWindow=60000  # IMPORTANT
            )
            logger.info("LIMIT order response: %s", order)
            return order
        except (BinanceAPIException, BinanceRequestException) as e:
            logger.exception("Failed to place limit order: %s", e)
            raise

    # ================================
    # STOP-LIMIT ORDER (BONUS)
    # ================================
    def place_stop_limit_order(self, symbol: str, side: str, quantity: float, price: float, stop_price: float, time_in_force="GTC"):
        try:
            logger.info(
                "Placing STOP_LIMIT order: symbol=%s side=%s qty=%s stop=%s price=%s tif=%s",
                symbol, side, quantity, stop_price, price, time_in_force
            )
            order = self.client.futures_create_order(
                symbol=symbol,
                side=side,
                type="STOP",
                timeInForce=time_in_force,
                quantity=quantity,
                price=str(price),
                stopPrice=str(stop_price),
                workingType="MARK_PRICE",
                recvWindow=60000  # IMPORTANT
            )
            logger.info("STOP_LIMIT order response: %s", order)
            return order
        except (BinanceAPIException, BinanceRequestException) as e:
            logger.exception("Failed to place stop-limit order: %s", e)
            raise
