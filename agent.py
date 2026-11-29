from dotenv import load_dotenv
from google import genai

load_dotenv()
client = genai.Client() 
def get_weather(city: str) -> str:
    "Get the current weather for the given city."
    weather_data={
        "tokyo": "18°C, Partly Cloudy",
        "london": "12°C, Rainy",
        "new york": "22°C, Sunny",
    }
    return weather_data.get(city.lower(), "Weather data not found.")
print(get_weather("Paris"))  # Example usage