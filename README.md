# Binance Futures Testnet Trading Bot

## Project Overview
This project is a Python CLI-based simplified trading bot designed for the Binance Futures Testnet (USDT-M). It provides a robust, reusable, and secure structure. The bot strictly enforces data validation, handles underlying REST API and network failures gracefully through custom exception logging, and provides an aesthetically pleasing, color-coded Command Line Interface (CLI) utilizing `typer` and `colorama`.

## Step-by-Step Setup Instructions

### 1. Prerequisites
Ensure you have Python 3.8+ installed on your machine.

### 2. Create and Activate a Virtual Environment
**Windows:**
```shell
python -m venv venv
.\venv\Scripts\activate
```

**macOS/Linux:**
```shell
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies
```shell
pip install -r requirements.txt
```

### 4. Setting up the `.env` File
1. Register an account and generate an API Key and Secret on the [Binance Futures Testnet](https://testnet.binancefuture.com/).
2. Create a file named `.env` in the root directory.
3. Add the following contents, replacing placeholder text with your actual generated credentials:
```env
BINANCE_API_KEY=your_testnet_api_key_here
BINANCE_API_SECRET=your_testnet_api_secret_here
```

## How to Run Examples

With the setup completed, you can place orders by executing `cli.py`. The CLI exposes the `trade` command. 

**Discover Options and Help Menu:**
```shell
python cli.py trade --help
```

### Example 1: Place a MARKET Order
*Executes an order immediately at the best available market price.*
```shell
python cli.py trade --symbol BTCUSDT --side BUY --type MARKET --quantity 0.01
```

### Example 2: Place a LIMIT Order
*Places an order at a specific price point. Requires the `--price` argument.*
```shell
python cli.py trade --symbol ETHUSDT --side SELL --type LIMIT --quantity 0.05 --price 4000
```

### Check Logs
Detailed diagnostic information, raw API requests, and responses will print out over time to `trading_bot.log` in the root folder automatically.

## Assumptions Made
* **Isolated Environment**: All operations strictly target the Binance Futures Testnet environment. No real funds are at risk.
* **Tether/Margined Base**: Assuming primary trading matches USDT-Margined (`USDT-M`) futures contracts (e.g., `BTCUSDT`, `ETHUSDT`).
* **Time In Force Condition**: Limit orders require a `Time-In-Force` parameter; this bot defaults to assuming `GTC` (Good-Till-Cancelled) for limit orders.

## Project Structure
```text
trading_bot/
│
├── bot/
│   ├── __init__.py           
│   ├── client.py           # Secure Binance Testnet client initialization
│   ├── logging_config.py   # Configures rotating file logs & color console outputs
│   ├── orders.py           # Core Binance logic (creating and interpreting orders)
│   └── validators.py       # Strict data validation layer for CLI input 
│
├── cli.py                  # CLI entry point wrapping the 'typer' application
├── requirements.txt        # Project dependencies
├── .env                    # Hidden environment file for secrets
├── .gitignore              # Ignores python cache, log files, and venv/
└── README.md               # User onboarding documentation
```
