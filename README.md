# Auto Trader with Telegram Parser

An automated cryptocurrency trading bot that monitors Telegram channels for trading signals and executes trades on Bybit exchange automatically. The bot parses trading signals from Telegram messages and places market orders with automatic stop-loss and take-profit management.

## Project Highlights

🚀 **Real-world Application**: Production-ready automated trading system integrating multiple APIs  
⚡ **Asynchronous Architecture**: Built with Python asyncio for high-performance event handling  
🔐 **API Integration**: Seamless integration with Telegram and Bybit exchange APIs  
📊 **Financial Logic**: Implements sophisticated risk management and position sizing algorithms  
🤖 **Automation**: Fully automated signal detection, order execution, and risk management  

## Features

- 🔔 **Telegram Signal Monitoring**: Automatically monitors specified Telegram channels for trading signals
- 📊 **Signal Parsing**: Detects trading signals with emoji indicators:
  - ✅ for **Long** positions
  - ⛔️ for **Short** positions
- 💱 **Automatic Trading**: Executes trades on Bybit exchange based on received signals
- 🎯 **Risk Management**: Automatically sets stop-loss and take-profit orders for each position
- 📈 **Symbol Detection**: Parses cryptocurrency ticker symbols from messages (e.g., `$BTC`, `$ETH`)
- 🧪 **Testnet Support**: Can operate on Bybit testnet for safe testing

## Tech Stack

### Core Technologies
- **Python 3.7+** - Programming language
- **Telethon** - Asynchronous Telegram MTProto API client library
- **pybit** - Official Python SDK for Bybit API

### Key Libraries & Tools
- **asyncio** - Asynchronous programming for event-driven architecture
- **re** - Regular expressions for text parsing
- **logging** - Comprehensive logging system
- **math** - Mathematical calculations for position sizing and risk management

### APIs & Integrations
- **Telegram API** - Real-time message monitoring and signal detection
- **Bybit Unified Trading API** - Cryptocurrency exchange integration for order execution

### Development Skills Demonstrated
- ✅ Asynchronous programming (async/await)
- ✅ Event-driven architecture
- ✅ API integration and REST API consumption
- ✅ Regex pattern matching and text parsing
- ✅ Financial calculations and risk management algorithms
- ✅ Real-time data processing
- ✅ Error handling and exception management
- ✅ Logging and debugging practices

## Architecture

The bot follows an **event-driven, asynchronous architecture**:

```
Telegram Channel → Event Handler → Signal Parser → Order Executor → Bybit Exchange
                                                      ↓
                                              Risk Manager (SL/TP)
```

**Key Components:**
1. **Telegram Client**: Maintains persistent connection using Telethon session
2. **Event Handler**: Listens for new messages using decorator pattern
3. **Signal Parser**: Extracts trading signals using regex and emoji detection
4. **Order Executor**: Calculates position sizes and executes market orders
5. **Risk Manager**: Automatically sets stop-loss and take-profit levels

## Prerequisites

- Python 3.7 or higher
- Telegram account with API credentials (api_id and api_hash)
- Bybit account with API key and secret
- Access to the Telegram channel you want to monitor

## Installation

1. Clone the repository:
```bash
git clone https://github.com/yourusername/Auto_Trader_with_tg_parser.git
cd Auto_Trader_with_tg_parser
```

2. Install required dependencies:
```bash
pip install telethon pybit
```

Alternatively, create a `requirements.txt` file:
```txt
telethon
pybit
```

Then install:
```bash
pip install -r requirements.txt
```

## Configuration

Before running the bot, you need to configure the following parameters in `main.py`:

### Telegram API Configuration

```python
api_id = 'your_telegram_api_id'
api_hash = 'your_telegram_api_hash'
phone_number = '+your_phone_number'
channel_username = '@your_channel_username'
```

**Getting Telegram API credentials:**
1. Go to [https://my.telegram.org](https://my.telegram.org)
2. Log in with your phone number
3. Go to "API development tools"
4. Create an application and get your `api_id` and `api_hash`

### Bybit API Configuration

```python
BYBIT_API_KEY = "your_bybit_api_key"
BYBIT_API_SECRET = "your_bybit_api_secret"
TESTNET = True  # Set to False for live trading
```

**Getting Bybit API credentials:**
1. Log in to your Bybit account
2. Go to API Management
3. Create a new API key with trading permissions
4. Save your API key and secret

### Trading Parameters

```python
symbol = "BTCUSDT"  # Default trading symbol
position_size_usd = 100  # Position size in USDT
risk_dollar = 1  # Risk per trade in dollars
take_profit_percent = 0.10  # Take profit: +10%
```

## Usage

1. Configure all the settings in `main.py` as described above
2. Run the bot:
```bash
python main.py
```

3. On first run, you'll be prompted to:
   - Enter the verification code sent to your Telegram account
   - Enter your 2FA password (if enabled)

4. The bot will start monitoring the specified Telegram channel for signals

5. When a signal is detected:
   - The bot will parse the ticker symbol and direction
   - Execute a market order on Bybit
   - Set stop-loss and take-profit orders automatically

## How It Works

1. **Signal Detection**: The bot listens for new messages in the specified Telegram channel
2. **Message Parsing**: 
   - Extracts ticker symbols from messages (format: `$SYMBOL`)
   - Detects trading direction based on emojis (✅ = long, ⛔️ = short)
3. **Order Execution**:
   - Calculates position size based on configured USD amount
   - Places a market order on Bybit
4. **Risk Management**:
   - Calculates stop-loss price based on risk parameters
   - Calculates take-profit price based on profit target
   - Sets both orders automatically

## Signal Format

The bot recognizes messages with the following format:
- Contains ticker symbols like `$BTC`, `$ETH`, `$SOL`, etc.
- Contains either ✅ (for long) or ⛔️ (for short)

Example signals:
```
✅ $BTC - Going long on Bitcoin
⛔️ $ETH - Short signal for Ethereum
```

## Logging

The bot logs all Bybit API interactions to `pybit.log` file for debugging and monitoring purposes.

## Technical Implementation Details

### Signal Processing
- **Pattern Recognition**: Uses regex (`r'\$\w+'`) to extract cryptocurrency ticker symbols
- **Emoji-based Direction Detection**: Binary classification based on Unicode emoji characters
- **Multiple Symbol Support**: Processes multiple tickers from a single message using set operations

### Order Management
- **Dynamic Position Sizing**: Calculates quantity based on USD amount and current market price
- **Lot Size Compliance**: Automatically rounds quantities to exchange minimum order requirements
- **Precision Handling**: Implements mathematical precision rounding based on instrument specifications

### Risk Management
- **Percentage-based Risk Calculation**: Converts dollar risk to percentage for dynamic stop-loss placement
- **Direction-aware Pricing**: Differentiates between long and short positions for SL/TP calculations
- **Automated Order Placement**: Sets conditional orders (stop-loss and take-profit) immediately after position opening

### Error Handling
- **Session Management**: Handles Telegram authentication with 2FA support
- **Connection Resilience**: Graceful error handling for API connection failures
- **Logging Integration**: Comprehensive logging for debugging and audit trails

## Important Warnings

⚠️ **USE AT YOUR OWN RISK**

- This bot executes real trades with real money (unless using testnet)
- Cryptocurrency trading involves significant financial risk
- Always test thoroughly on testnet before using with real funds
- Monitor the bot regularly and be prepared to intervene if necessary
- Past performance does not guarantee future results
- Never share your API keys or Telegram credentials

## Disclaimer

This software is provided "as is", without warranty of any kind. The authors are not responsible for any financial losses incurred while using this bot. Cryptocurrency trading carries substantial risk of loss and is not suitable for every investor.

## License

This project is open source and available under the MIT License.

## Contributing

Contributions, issues, and feature requests are welcome! Feel free to check the issues page.

## Support

If you encounter any issues or have questions, please open an issue on GitHub.

---

**Happy Trading! 📈📉**

