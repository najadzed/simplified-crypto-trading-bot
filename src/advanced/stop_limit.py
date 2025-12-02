from ..client import BinanceFuturesClient

def place_stop_limit_order(symbol: str, side: str, quantity: float, price: float, stop_price: float):
    client = BinanceFuturesClient()
    return client.place_stop_limit_order(symbol, side, quantity, price, stop_price)
