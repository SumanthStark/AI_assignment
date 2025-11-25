import sys, os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from app.weather_api import WeatherClient

client = WeatherClient()

city = "hyderabad"

print("Testing weather API...")
data = client.get_weather(city)
print("RESULT:", data)
