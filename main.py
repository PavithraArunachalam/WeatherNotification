import requests

API_KEY = "your_openweather_api_key"
CITY = "Paris"
BOT_TOKEN = "your_telegram_bot_token"
CHAT_ID = "your_chat_id"

def get_weather():
    url = f"http://api.openweathermap.org/data/2.5/weather?q={CITY}&appid={API_KEY}&units=metric"
    data = requests.get(url).json()

    temp = data["main"]["temp"]
    weather = data["weather"][0]["description"]

    return f"Weather in {CITY}: {temp}°C, {weather}"

def send_telegram(msg):
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    requests.post(url, data={"chat_id": CHAT_ID, "text": msg})

if __name__ == "__main__":
    weather = get_weather()
    send_telegram(weather)
