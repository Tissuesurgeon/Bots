from api_test import *


# ---------------------------------------------------
# BACKGROUND ALERT CHECKER
# ---------------------------------------------------
def alert_checker():
    while True:


        for chat_id in list(alerts.keys()):
                for alert in alerts[chat_id]:
                    symbol = alert["symbol"]
                    target = alert["target"]
                    action = alert["action"]
                    price_binance = get_price_binance(symbol)

                    if price_binance is None:
                        continue

                    # Trigger alert

                    if action == 0 and price_binance <= target:
                        send_message(
                                chat_id,
                                f"🚨 ALERT: {symbol} has reached ${price_binance} (target: ${target})"
                            )
                        alerts[chat_id].remove(alert)
                        

                        
                            

                    elif action == 1 and price_binance >= target:
                        send_message(
                                chat_id,
                                f"🚨 ALERT: {symbol} has reached ${price_binance} (target: ${target})"
                            )
                        alerts[chat_id].remove(alert)

                if not alerts[chat_id]:

                    del alerts[chat_id]
        

        time.sleep(3)


# Start alert checker thread
threading.Thread(target=alert_checker, daemon=True).start()