import requests

token = '8018786098:AAF0JiZlXHuHlauNN_ZAgkalr3EWe9HIQK0'

def sendMessage (chat_id: str, message:str) -> dict:
    """
    :param chat_id:
    :param message:
    :return:
    ex. chat_id = '904574969'
    ex. message = 'message = "<strong>CHAN</strong>\n"'
    """

    url = f"https://api.telegram.org/bot{token}/sendMessage"

    payload = {
        "chat_id": chat_id,
        "text": message,
        "parse_mode": "HTML"
    }
    r = requests.post(url, data=payload)
    return (r.json())