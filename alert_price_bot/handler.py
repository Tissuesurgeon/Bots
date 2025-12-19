from api_test import *
from alert_checker import *


def handle_message(chat_id, text):
    parts = text.lower().split()

    # ---------------------
    # PRICE CHECK COMMAND
    # ---------------------
    if parts[0] == "/price":
        if len(parts) < 2:
            return send_message(chat_id, "Usage: /price btc")

        coin = parts[1]

        

        price = get_price_binance(coin)
        

        return send_message(chat_id, f"💰 Current price of {coin.upper()} = ${price}")

    # ---------------------
    # SET PRICE ALERT
    # ---------------------
    if parts[0] == "/alert":

        current_price = float(get_price_binance(parts[1]))

        if len(parts) < 3:
            return send_message(chat_id, "Usage: /alert btc 95000")

        coin = parts[1]
        target = float(parts[2])

        

        if chat_id not in alerts:
            alerts[chat_id] = []

        
        if target > current_price:
            alerts[chat_id].append({
            "symbol": coin,
            "target": target,
            "action": 1
            })
        elif target < current_price:
            alerts[chat_id].append({
            "symbol": coin,
            "target": target,
            "action": 0
            })


        return send_message(
            chat_id,
            f"🔔 Alert set!\nI will notify you when {coin.upper()} hits ${target}"
        )

    # ---------------------
    # HELP MESSAGE
    # ---------------------
    help_text = (
        "🤖 *Crypto Price & Alert Bot*\n\n"
        "Commands:\n"
        "/price btc — get current price\n"
        "/alert btc 95000 — set price alert\n"
        "\nSupport only coins listed on Binance at the moment"
    )
    send_message(chat_id, help_text)
