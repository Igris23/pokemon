import asyncio
from telethon import TelegramClient, events
import time
import requests
import hmac, hashlib

# Настройки Telegram
api_id = 'YOUR_API_ID'
api_hash = 'YOUR_API_HASH'
channel_username = 'канал_или_бот_сигналов'

# Настройки MEXC
api_key = 'YOUR_MEXC_API_KEY'
api_secret = 'YOUR_SECRET'
symbol = 'BTC_USDT'
position_size = 10  # USDT

# Создание Telegram-клиента
client = TelegramClient('session', api_id, api_hash)

def sign_request(params, secret):
    query = '&'.join([f"{k}={v}" for k, v in sorted(params.items())])
    return hmac.new(secret.encode(), query.encode(), hashlib.sha256).hexdigest()

async def open_trade(side):
    timestamp = int(time.time() * 1000)
    params = {
        "symbol": symbol,
        "price": "",  # по рынку
        "vol": position_size,
        "side": 1 if side == "BUY" else 2,
        "type": 1,  # рыночный ордер
        "open_type": 1,
        "position_id": 0,
        "leverage": 50,
        "external_oid": str(int(time.time())),
        "stop_loss_price": "",
        "take_profit_price": "",
        "position_mode": 1,
        "timestamp": timestamp,
    }
    signature = sign_request(params, api_secret)
    headers = {
        "ApiKey": api_key,
        "Request-Time": str(timestamp),
        "Signature": signature,
        "Content-Type": "application/json"
    }

    r = requests.post("https://contract.mexc.com/api/v1/private/order", json=params, headers=headers)
    print(r.json())

    # Закрытие позиции через минуту
    await asyncio.sleep(75)
    close_params = {
        "symbol": symbol,
        "timestamp": int(time.time() * 1000),
    }
    signature = sign_request(close_params, api_secret)
    headers["Signature"] = signature
    r = requests.post("https://contract.mexc.com/api/v1/private/order/close-position", json=close_params, headers=headers)
    print("Закрытие позиции:", r.json())

@client.on(events.NewMessage(chats=channel_username))
async def handler(event):
    msg = event.message.message.lower()
    if "long" in msg or "buy" in msg:
        await open_trade("BUY")
    elif "short" in msg or "sell" in msg:
        await open_trade("SELL")

client.start()
client.run_until_disconnected()
