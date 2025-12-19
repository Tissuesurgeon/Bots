import requests
import time
import threading



# -------------------------------
# CONFIG
# -------------------------------

TOKEN = f'{token}'

turl = f"https://api.telegram.org/bot{TOKEN}/"


APIs = {
    'binance': 'https://api.binance.com/api/v3/ticker/price?',
    'bybit': 'https://api.bybit.com/v5/market/tickers?category=linear&',
    'bitget': 'https://api.bitget.com/api/v2/spot/market/tickers?'
}

# Store alerts: {chat_id: [{symbol, target_price}]}
alerts = {}






# ---------------------------------------------------
# FETCH CRYPTO PRICE FROM BINANCE
# ---------------------------------------------------

def get_price_binance(ticker):

    try:
        ticker = ticker.upper() + 'USDT'

        burl = f"{APIs['binance']}symbol={ticker}"
        res = requests.get(burl).json()
        return float(res["price"])
    
    except requests.exceptions.RequestException as e:
        print(f"Error fetching price: {e}")
        return None
        

    
    

# ---------------------------------------------------
# TELEGRAM API HELPERS
# ---------------------------------------------------

#function gets the message sent by a user from the bot

def get_userInput(offset=None):
    url = turl + "getUpdates"
    params = {"offset": offset}
    response = requests.get(url,params=params)
    data = response.json()

    return data


def send_message(chat_id, text):
    url = turl + "sendMessage"
    params = {"chat_id": chat_id, "text": text}
    requests.get(url, params=params)

