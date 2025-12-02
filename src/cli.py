import argparse
import logging
from logging.handlers import RotatingFileHandler

from .config import VALID_SIDES, VALID_ORDER_TYPES, DEFAULT_SYMBOL
from .market_orders import place_market_order
from .limit_orders import place_limit_order
from .advanced.stop_limit import place_stop_limit_order

LOG_FILE = "bot.log"

def setup_logging():
    logger = logging.getLogger()
    logger.setLevel(logging.INFO)

    # Log to file
    file_handler = RotatingFileHandler(LOG_FILE, maxBytes=1_000_000, backupCount=3)
    file_handler.setLevel(logging.INFO)
    file_handler.setFormatter(logging.Formatter(
        "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
    ))

    # Log to console
    console_handler = logging.StreamHandler()
    console_handler.setLevel(logging.INFO)
    console_handler.setFormatter(logging.Formatter(
        "%(asctime)s - %(levelname)s - %(message)s"
    ))

    logger.addHandler(file_handler)
    logger.addHandler(console_handler)


def parse_args():
    parser = argparse.ArgumentParser(
        description="Simplified Binance Futures Testnet Trading Bot"
    )
    parser.add_argument("--symbol", type=str, help="Trading pair symbol, e.g. BTCUSDT")
    parser.add_argument("--side", type=str, choices=VALID_SIDES, help="BUY or SELL")
    parser.add_argument("--type", type=str, choices=VALID_ORDER_TYPES, help="Order type")
    parser.add_argument("--quantity", type=float, help="Order quantity")
    parser.add_argument("--price", type=float, help="Price (for LIMIT / STOP_LIMIT)")
    parser.add_argument("--stop_price", type=float, help="Stop price (for STOP_LIMIT)")
    return parser.parse_args()


def validate_inputs(symbol, side, order_type, quantity, price=None, stop_price=None):
    if symbol is None:
        symbol = input(f"Symbol [{DEFAULT_SYMBOL}]: ") or DEFAULT_SYMBOL

    if side is None:
        side = input("Side (BUY/SELL): ").upper()
    if side not in VALID_SIDES:
        raise ValueError(f"Invalid side: {side}. Must be one of {VALID_SIDES}.")

    if order_type is None:
        order_type = input("Order type (MARKET/LIMIT/STOP_LIMIT): ").upper()
    if order_type not in VALID_ORDER_TYPES:
        raise ValueError(f"Invalid order type: {order_type}. Must be one of {VALID_ORDER_TYPES}.")

    if quantity is None:
        quantity = float(input("Quantity: "))
    if quantity <= 0:
        raise ValueError("Quantity must be positive.")

    if order_type in ("LIMIT", "STOP_LIMIT"):
        if price is None:
            price = float(input("Limit price: "))
        if price <= 0:
            raise ValueError("Price must be positive.")

    if order_type == "STOP_LIMIT":
        if stop_price is None:
            stop_price = float(input("Stop price: "))
        if stop_price <= 0:
            raise ValueError("Stop price must be positive.")

    return symbol.upper(), side, order_type, quantity, price, stop_price


def main():
    setup_logging()
    logger = logging.getLogger(__name__)

    args = parse_args()

    try:
        symbol, side, order_type, qty, price, stop_price = validate_inputs(
            args.symbol, args.side, args.type, args.quantity, args.price, args.stop_price
        )
    except ValueError as e:
        logger.error("Validation error: %s", e)
        print(f"❌ Input error: {e}")
        return

    logger.info(
        "Received order request: symbol=%s side=%s type=%s qty=%s price=%s stop_price=%s",
        symbol, side, order_type, qty, price, stop_price
    )

    try:
        if order_type == "MARKET":
            res = place_market_order(symbol, side, qty)
        elif order_type == "LIMIT":
            res = place_limit_order(symbol, side, qty, price)
        elif order_type == "STOP_LIMIT":
            res = place_stop_limit_order(symbol, side, qty, price, stop_price)
        else:
            raise ValueError(f"Unsupported order type: {order_type}")

        print("\n✅ ORDER PLACED SUCCESSFULLY")
        print(f"Symbol      : {res.get('symbol')}")
        print(f"Side        : {res.get('side')}")
        print(f"Type        : {res.get('type')}")
        print(f"Status      : {res.get('status')}")
        print(f"Order ID    : {res.get('orderId')}")
        print(f"Client ID   : {res.get('clientOrderId')}")
        print(f"ExecutedQty : {res.get('executedQty')}")
        print(f"OrigQty     : {res.get('origQty')}")
        print(f"Price       : {res.get('price')}")
        print(f"Update Time : {res.get('updateTime')}")
        print()
        print("📜 Full response logged to bot.log")
    except Exception as e:
        logger.exception("Order placement failed: %s", e)
        print(f"❌ Order placement failed: {e}")


if __name__ == "__main__":
    main()
