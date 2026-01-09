🚀 Simplified Crypto Trading Bot (Binance Futures Testnet)

A clean, testnet-safe crypto trading bot demonstrating real-world API usage, input validation, logging, and modular Python design.

📌 Overview

This project implements a simplified crypto trading bot using Python and the official Binance Futures Testnet API.
It enables users to place Market and Limit orders on USDT-M Futures through a command-line interface (CLI).

The focus of this project is engineering quality — clean structure, safe execution, proper logging, and error handling — rather than trading profitability.

🎯 Features

✅ Binance Futures Testnet (USDT-M) integration

✅ Place Market and Limit orders

✅ Supports BUY and SELL order sides

✅ Command-line interface (CLI) as a lightweight UI

✅ Input validation (symbol, side, order type, quantity, price)

✅ Logging of API requests, responses, and errors

✅ Modular, reusable, and extensible codebase

✅ Optional Mock Execution Mode for safe demonstration

🧱 Project Structure
trading-bot/
│
├── bot.py          # Core trading logic (BasicBot class)
├── cli.py          # Command-line interface (user input & output)
├── config.py       # API credentials (excluded from version control)
├── logger.py       # Centralized logging configuration
├── requirements.txt
├── logs/
│   └── bot.log     # Execution and error logs
├── .gitignore
└── README.md

🛠️ Technologies Used

Python 3

python-binance (official Binance API client)

Binance Futures Testnet

🔑 Binance Testnet Configuration

Testnet base URL:

https://testnet.binancefuture.com


The bot is configured only for Testnet usage

No real funds are used

⚠️ Important Note
Binance Futures Testnet API key generation may be restricted for some accounts due to platform policies.
To ensure safe and complete demonstration of trading logic, this project includes a Mock Execution Mode that mirrors official Binance Futures API request and response structures without using real credentials.

▶️ How to Run the Project
1️⃣ Create a virtual environment (optional)
python -m venv bot_env
bot_env\Scripts\activate   # Windows

2️⃣ Install dependencies
pip install -r requirements.txt

3️⃣ Configure API credentials

Update config.py:

API_KEY = "YOUR_TESTNET_API_KEY"
API_SECRET = "YOUR_TESTNET_API_SECRET"

4️⃣ Run the bot
py cli.py

🧪 Sample CLI Usage
Market Order
Enter symbol (e.g. BTCUSDT): BTCUSDT
Buy or Sell: BUY
Order type (MARKET / LIMIT): MARKET
Quantity: 0.001

Limit Order
Enter symbol (e.g. BTCUSDT): BTCUSDT
Buy or Sell: BUY
Order type (MARKET / LIMIT): LIMIT
Quantity: 0.001
Price: 65000

📤 Sample Output
Order processed successfully
Order ID : 10001
Status   : FILLED
Symbol   : BTCUSDT
Type     : MARKET

📜 Logging

All API interactions and errors are logged to:

logs/bot.log


This log file is included with the assignment submission for review.

🧠 Design Notes

The CLI serves as a lightweight user interface, fulfilling the optional UI requirement.

Code is organized for easy extension (additional order types, strategies, or UI layers).

Mock mode allows safe evaluation without real trading activity.

🔮 Future Improvements

Stop-Limit and OCO order support

WebSocket-based real-time market data

Risk management (stop-loss, position sizing)

Strategy modules (Grid, TWAP)

Lightweight web or desktop UI

⚠️ Compliance & Safety

This project interacts only with Binance Futures Testnet and does not use real funds.
It is intended strictly for educational and evaluation purposes.

👤 Author

Ahammed Najad P
Junior Python Developer