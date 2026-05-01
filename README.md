# Simplified Trading Bot (Binance Futures Testnet)

A Python application that places Market and Limit orders on the Binance Futures Testnet (USDT-M). It uses `python-binance` for API interactions and `click` for the CLI.

## Prerequisites

1. Register for a Binance Futures Testnet account: [https://testnet.binancefuture.com](https://testnet.binancefuture.com)
2. Generate API credentials for your testnet account.
3. Install Python 3.7+

## Setup

1. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Create a `.env` file in the root directory (where `cli.py` is located) and add your testnet credentials:
   ```env
   BINANCE_TESTNET_API_KEY=your_api_key_here
   BINANCE_TESTNET_API_SECRET=your_api_secret_here
   ```

## Usage

Run the bot using the command line interface:

```bash
python cli.py --symbol <SYMBOL> --side <BUY|SELL> --type <MARKET|LIMIT> --quantity <QTY> [--price <PRICE>]
```

### Examples

**Market Order (BUY)**
```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.01
```

**Limit Order (SELL)**
```bash
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.01 --price 65000.00
```

## Web UI (Bonus)

This project also includes a beautiful, lightweight Web User Interface built with Streamlit.

To launch the Web UI:
```bash
streamlit run app.py
```
This will open a web browser automatically where you can enter your order details visually and click "Place Order"!

## Features
- **Validation**: Ensures inputs are valid (e.g., correct symbol format, valid sides/types, positive quantities).
- **Error Handling**: Gracefully handles network failures, API errors, and invalid configurations.
- **Logging**: All API requests, responses, and errors are logged to `trading_bot.log`.

## Assumptions
- The user will operate strictly on the Binance Futures Testnet (USDT-M).
- Quantities provided conform to the step size requirements of the specific trading pair on Binance.

## Log Files
The repository expects you to provide output from your test runs in `trading_bot.log`. Sample run logs are generated automatically when placing orders.
