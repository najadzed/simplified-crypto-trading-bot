from .client import BinanceFuturesClient

def place_market_order(symbol: str, side: str, quantity: float):
    client = BinanceFuturesClient()
    return client.place_market_order(symbol, side, quantity)
