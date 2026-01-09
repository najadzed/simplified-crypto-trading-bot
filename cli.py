from bot import BasicBot
from config import API_KEY, API_SECRET

def main():
    bot = BasicBot(API_KEY, API_SECRET)

    # ---- SYMBOL ----
    symbol = input("Enter symbol (e.g. BTCUSDT): ").strip().upper()
    if not symbol.endswith("USDT"):
        print("Invalid symbol. Example: BTCUSDT, ETHUSDT")
        return

    # ---- SIDE ----
    side = input("Buy or Sell: ").strip().upper()
    if side not in ["BUY", "SELL"]:
        print("Invalid side. Use BUY or SELL.")
        return

    # ---- ORDER TYPE ----
    order_type = input("Order type (MARKET / LIMIT): ").strip().upper()
    if order_type not in ["MARKET", "LIMIT"]:
        print("Invalid order type.")
        return

    # ---- QUANTITY ----
    try:
        quantity = float(input("Quantity: "))
        if quantity <= 0:
            raise ValueError
    except ValueError:
        print("Quantity must be a positive number.")
        return

    # ---- PLACE ORDER ----
    if order_type == "MARKET":
        result = bot.place_market_order(symbol, side, quantity)

    else:
        try:
            price = float(input("Price: "))
            if price <= 0:
                raise ValueError
        except ValueError:
            print("Price must be a positive number.")
            return

        result = bot.place_limit_order(symbol, side, quantity, price)

    # ---- OUTPUT ----
    if result:
        print("\n✅ Order processed successfully")
        print("Order ID :", result.get("orderId"))
        print("Status   :", result.get("status"))
        print("Symbol   :", result.get("symbol"))
        print("Type     :", result.get("type"))
    else:
        print("\n❌ Order failed. Check logs.")

if __name__ == "__main__":
    main()
