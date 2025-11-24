import re
from telethon import TelegramClient, events
from telethon import errors
from pybit.unified_trading import HTTP
import logging
import math

api_id = '0000000'
api_hash = '00000000dfghdghf'
phone_number = '+48000000000'
channel_username = '@testingmyapp777'

# Настройки API
BYBIT_API_KEY = "your_api_key"
BYBIT_API_SECRET = "your_api_secret"
TESTNET = True  # True = тестовая сеть (https://testnet.bybit.com)

# Торговые параметры
symbol = "BTCUSDT"
trade_direction = ""  # "long" или "short"
position_size_usd = 100  # Размер позиции в USDT
risk_dollar = 1  # Риск на сделку в долларах
take_profit_percent = 0.10  # +10% тейк-профит


client = TelegramClient('session_name', api_id, api_hash)

async def connect_client():

    try:
        await client.start(
            phone=lambda: phone_number,
            code_callback=lambda: input('Enter code: '),
            password=lambda: input('Enter 2FA password: ')
        )
        print("Successfully connected!")
        return client
    except errors.SessionPasswordNeededError:
        password = input("Enter 2FA password: ")
        await client.sign_in(password=password)
        print("Successfully connected with 2FA!")
        return client
    except Exception as e:
        print(f"Connection failed: {str(e)}")
        return None

@client.on(events.NewMessage(chats=channel_username))
async def message_handler(event):
    message_text = event.message.text
    results = []
    trade_direction = ""
    symbol = ""

    tickers = re.findall(r'\$\w+', message_text)

    if '✅' in message_text:
        trade_direction = 'long'
    elif '⛔️' in message_text:
        trade_direction = 'short'

    if tickers and trade_direction:
        for ticker in set(tickers):
            symbol = ticker[1:] + 'USDT'
            results.append(f"{ticker}: {trade_direction}")

        if results:
            print("Find signals:")
            print(f"{symbol} {trade_direction}")
            open_position(symbol, trade_direction)
            print('-' * 30)



# Logging
logging.basicConfig(filename="pybit.log", level=logging.DEBUG,
                    format="%(asctime)s %(levelname)s %(message)s")

# Bybit connect
session = HTTP(
    api_key=BYBIT_API_KEY,
    api_secret=BYBIT_API_SECRET,
    testnet=TESTNET,
)

def get_lot_size(symbol):
    """Получить минимальный шаг количества (lot size)"""
    info = session.get_instruments_info(category="linear", symbol=symbol)
    lot_size_filter = info['result']['list'][0]['lotSizeFilter']
    min_qty = float(lot_size_filter['minOrderQty'])
    return min_qty

def round_qty(qty, min_qty):
    """Правильное округление количества"""
    precision = int(abs(math.log10(min_qty)))
    return round(qty, precision)

def open_position(symbol, direction):
    """Открытие позиции с выставлением стопа и тейка"""
    # Получение баланса
    balance = session.get_wallet_balance(accountType="UNIFIED")
    print("Текущий баланс:", balance['result']['list'][0]['totalWalletBalance'], "USDT")

    # Получение текущей цены
    orderbook = session.get_orderbook(category="linear", symbol=symbol)
    current_price = float(orderbook['result']['b'][0][0])
    print(f"Текущая цена {symbol}: {current_price}")




    ####if direction == "" - > nothing

    # Направление сделки
    side = "Buy" if direction.lower() == "long" else "Sell"



    # Размер позиции
    min_qty = get_lot_size(symbol)
    qty = position_size_usd / current_price
    qty = round_qty(qty, min_qty)
    print(f"Размер позиции: {qty} {symbol}")

    # Открытие позиции
    order = session.place_order(
        category="linear",
        symbol=symbol,
        side=side,
        orderType="Market",
        qty=qty,
        timeInForce="GTC",
    )
    print("Открыта позиция:", order)




    # Расчет цен стопа и тейка
    risk_percent = risk_dollar / position_size_usd
    if direction.lower() == "long":
        stop_loss_price = current_price * (1 - risk_percent)
        take_profit_price = current_price * (1 + take_profit_percent)
    else:
        stop_loss_price = current_price * (1 + risk_percent)
        take_profit_price = current_price * (1 - take_profit_percent)

    stop_loss_price = round(stop_loss_price, 2)
    take_profit_price = round(take_profit_price, 2)

    print(f"Стоп-лосс: {stop_loss_price}, Тейк-профит: {take_profit_price}")

    # Выставление стоп-лосса и тейк-профита
    session.set_trading_stop(
        category="linear",
        symbol=symbol,
        stopLoss=str(stop_loss_price),
        takeProfit=str(take_profit_price),
    )
    print("Стоп-лосс и тейк-профит успешно установлены!")

async def main():
    await connect_client()
    print("Успешное подключение!")
    await client.run_until_disconnected()

if __name__ == '__main__':
    import asyncio
    asyncio.run(main())
