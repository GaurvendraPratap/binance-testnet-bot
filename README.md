# Binance Futures Testnet Trading Bot

A simplified Python application built to place Market and Limit orders on the Binance Futures Testnet via CLI. It demonstrates clean architecture, separated concerns, input validation, and proper error handling.

## Requirements
* Python 3.8+
* Binance Futures Testnet API Keys

## Setup Instructions

1. **Clone the repository / Extract the folder**
   \`\`\`bash
   cd trading_bot
   \`\`\`

2. **Create and activate a virtual environment**
   \`\`\`bash
   python -m venv venv
   # Windows:
   venv\\Scripts\\activate
   # Mac/Linux:
   # source venv/bin/activate
   \`\`\`

3. **Install dependencies**
   \`\`\`bash
   pip install -r requirements.txt
   \`\`\`

4. **Environment Variables**
   Create a \`.env\` file in the root directory and add your Binance Testnet keys:
   \`\`\`env
   BINANCE_API_KEY=your_testnet_api_key_here
   BINANCE_API_SECRET=your_testnet_api_secret_here
   BINANCE_BASE_URL=https://testnet.binancefuture.com
   \`\`\`

## How to Run Examples

Use the \`cli.py\` file to place orders. The CLI accepts specific arguments for symbol, side, type, quantity, and price.

**1. Place a MARKET Order**
(Buy 0.01 BTC at the current market price)
\`\`\`bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --qty 0.01
\`\`\`

**2. Place a LIMIT Order**
(Sell 0.01 BTC at a target price, e.g., $75,000)
\`\`\`bash
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --qty 0.01 --price 75000
\`\`\`

## Assumptions Made
* Testnet Environment:  The bot is strictly designed for the Binance Futures Testnet. It assumes the user has created testnet API credentials.

* Symbol Format: The user provides valid symbols supported by Binance Futures (e.g., BTCUSDT, ETHUSDT) without any separators.

* GTC for Limit Orders: All LIMIT orders are placed with the timeInForce parameter set to 'GTC' (Good Till Canceled) by default.

* Base Currency: All examples and testing are assumed to be against USDT pairs (USDT-M Futures).

## Error Handling and Validation
* The application validates inputs (e.g., negative quantities, missing prices for LIMIT orders) before making any API calls.
* API errors (like placing a limit price too far from the current market price) are caught gracefully and displayed without crashing the application.

## Logging
All API requests, responses, and errors are logged to \`trading_bot.log\` in the root directory.