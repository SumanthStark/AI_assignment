# app/weather_api.py
import os
import requests
from dotenv import load_dotenv 
load_dotenv() 

class WeatherClient:
    def __init__(self):
        self.api_key = os.getenv("OPENWEATHER_API_KEY")
        if not self.api_key:
            raise ValueError("OPENWEATHER_API_KEY not set in .env")

    def get_weather(self, city: str):
        url = (
            f"https://api.openweathermap.org/data/2.5/weather"
            f"?q={city}&appid={self.api_key}&units=metric"
        )
        response = requests.get(url)
        response.raise_for_status()
        return response.json()


def format_weather_json(data: dict) -> str:
    """Convert raw OpenWeather JSON into readable text."""
    
    try:
        name = data.get("name", "Unknown")
        weather = data["weather"][0]["description"].title()
        temp = data["main"]["temp"]
        feels = data["main"]["feels_like"]
        humidity = data["main"]["humidity"]
        wind = data["wind"]["speed"]

        return (
            f"Weather in {name}:\n"
            f"- Condition: {weather}\n"
            f"- Temperature: {temp}°C\n"
            f"- Feels Like: {feels}°C\n"
            f"- Humidity: {humidity}%\n"
            f"- Wind Speed: {wind} m/s"
        )
    
    except Exception as e:
        return f"Error formatting weather data: {e}"
