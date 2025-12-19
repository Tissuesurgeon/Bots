from api_test import *
from handler import *
from alert_checker import *



def main():

    print("Bot is running...")
    last_update_id = None

    while True:
        updates = get_userInput(last_update_id)

        if "result" in updates:
            for update in updates["result"]:
                if "message" not in update:
                    continue

                text = update["message"]["text"]
                chat_id = update["message"]["chat"]["id"]
                update_id = update["update_id"]

                handle_message(chat_id, text)

                last_update_id = update_id + 1

                if alerts == {}:
                    continue
                else:
                    print(alerts)

        time.sleep(1)


if __name__ == "__main__":
    main()

