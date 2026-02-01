# Binance Futures Testnet Trading Bot (Python)

A simplified Python trading bot that places **MARKET** and **LIMIT** orders on **Binance USDT-M Futures Testnet** using a clean, modular architecture with CLI input, validation, logging, and error handling.

This project was implemented as part of a **Python Developer application task**.

---

## Features

- Place **MARKET** and **LIMIT** orders on Binance Futures Testnet
- Supports both **BUY** and **SELL** sides
- Command-line interface (CLI) using `argparse`
- Input validation with clear error messages
- Structured, reusable codebase
- Centralized logging to a log file
- Exception handling for:
  - invalid inputs
  - API errors
  - network failures

---

## Project Structure

trading_bot/
│
├── bot/
│   ├── __init__.py
│   ├── client.py
│   ├── orders.py
│   ├── validators.py
│   └── logging_config.py
│
├── cli.py
├── requirements.txt
├── README.md
└── .env   (not committed)



---

## Setup Instructions

### 1. Create Binance Futures Testnet Account

- Visit: https://testnet.binancefuture.com
- Activate Futures Testnet
- Generate API Key and Secret
- Enable:
  - Futures permission
  - Read permission
- Disable IP restriction (for simplicity)

---

### 2. Clone Repository

```bash
git clone <repository-url>
cd trading_bot
```
### 3. Insall requirement
```bash
pip install -r requirements.txt

```
### 4. Create the env
```bash
API_KEY=your_testnet_api_key
API_SECRET=your_testnet_api_secret
```
## Run the cli

#### Palce Market Order
```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.003
```




## Sample Output 

📤 Order Request
----------------
Symbol     : BTCUSDT
Side       : BUY
Type       : MARKET
Quantity   : 0.003
