from .client import BinanceFuturesClient

def place_limit_order(symbol: str, side: str, quantity: float, price: float):
    client = BinanceFuturesClient()
    return client.place_limit_order(symbol, side, quantity, price)
