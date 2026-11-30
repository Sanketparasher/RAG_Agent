from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()
client = genai.Client() 
def get_weather(city: str) -> str:
    "Get the current weather for the given city."
    weather_data={
        "tokyo": "18°C, Partly Cloudy",
        "london": "12°C, Rainy",
        "new york": "22°C, Sunny",
        "delhi": "08°C, Cold"
    }
    return weather_data.get(city.lower(), "Weather data not found.")
def convert_currency(amount: float, from_currency: str, to_currency: str) -> str:
    """Convert an amount from one currency to another."""
    rates_in_usd = {"USD": 1.0, "EUR": 1.08, "GBP": 1.27, "JPY": 0.0065, "INR": 0.011}
    from_code = from_currency.upper()
    to_code = to_currency.upper()
    if from_code not in rates_in_usd or to_code not in rates_in_usd:
        return "Currency not supported."
    result = (amount * rates_in_usd[from_code]) / rates_in_usd[to_code]
    return f"{amount} {from_code} = {result:.2f} {to_code}"

response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents="I'm traveling to Delhi with 100 USD. What's the weather there and how much is that in INR?",
    config=types.GenerateContentConfig(tools=[get_weather, convert_currency]),
)
print(response.text)