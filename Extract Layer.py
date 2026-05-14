import requests
from datetime import datetime

class ExtractWeather:

    def __init__(self, api_key):
        self.api_key = api_key

    def fetch_weather(self, city):

        url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={self.api_key}"

        response = requests.get(url)

        data = response.json()

        return {
            "city": data["name"],
            "temperature": data["main"]["temp"],
            "humidity": data["main"]["humidity"],
            "weather": data["weather"][0]["description"],
            "timestamp": str(datetime.now())
        }