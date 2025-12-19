# 🤖 Crypto Price & Alert Bot

A lightweight Telegram bot that monitors cryptocurrency prices in real-time using the Binance API. Set custom price alerts and get notified instantly when your targets are hit.

## 🚀 Features

- **Real-time Price Checks**: Get the current price of any coin on Binance.
- **Custom Price Alerts**: Set alerts for when a coin goes above or below a specific price.
- **Multi-threaded Monitoring**: Background monitoring ensures alerts are triggered without delay.
- **User-friendly Commands**: Simple Telegram commands to interact with the bot.

## 🛠️ Installation

1.  **Clone the repository**
    ```bash
    git clone https://github.com/Tissuesurgeon/Bots.git
    cd Bots/alert_price_bot
    ```

2.  **Install Dependencies**
    ```bash
    pip install requests
    ```

3.  **Configuration**
    Open `api_test.py` and set your Telegram Bot Token:
    ```python
    # In api_test.py
    TOKEN = 'YOUR_TELEGRAM_BOT_TOKEN'
    ```

4.  **Run the Bot**
    ```bash
    python main.py
    ```

## 🎮 Usage

Interact with the bot on Telegram using these commands:

-   **check price**:
    ```text
    /price <symbol>
    Example: /price btc
    ```

-   **Set Alert**:
    ```text
    /alert <symbol> <target_price>
    Example: /alert btc 95000
    ```
    *The bot will notify you when Bitcoin hits $95,000.*

## 📂 Project Structure

-   `main.py`: Entry point of the application. Handles the main loop.
-   `handler.py`: Processes incoming Telegram messages and commands.
-   `alert_checker.py`: Background thread that checks active alerts against current prices.
-   `api_test.py`: Configuration and API helper functions (Binance & Telegram).

## ⚠️ Requirements

-   Python 3.x
-   A valid Telegram Bot Token (from [@BotFather](https://t.me/BotFather))
-   Internet connection for API access
