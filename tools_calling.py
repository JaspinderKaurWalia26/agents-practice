
import ollama
import json
import requests
import re

def get_coordinates(city):
    # Convert city name into latitude and longitude using geocoding API
    url = f"https://geocoding-api.open-meteo.com/v1/search?name={city}"
    response = requests.get(url)
    data = response.json()

    # If no results found, return None
    if "results" not in data or len(data["results"]) == 0:
        return None

    # Take the first matched result
    result = data["results"][0]
    return result["latitude"], result["longitude"]


def get_weather(latitude, longitude):
    # Fetch current weather data using latitude and longitude
    response = requests.get(
        f"https://api.open-meteo.com/v1/forecast"
        f"?latitude={latitude}&longitude={longitude}"
        f"&current=temperature_2m,wind_speed_10m"
    )
    return response.json()["current"]


# Message sent to the model to extract only city name from user query
messages = [
    {
        "role": "system",
        "content": (
            "You are an AI assistant. "
            "Extract ONLY the city name from user input. "
            "Return ONLY JSON in this format: {\"city\": \"Paris\"}. "
            "Do not add explanation or extra text."
        )
    },
    {
        "role": "user",
        "content": "What is the weather in Paris?"
    }
]

# Call Ollama model
response = ollama.chat(
    model="llama3.2:1b",
    messages=messages
)

# Get raw output from model
raw_output = response["message"]["content"]
print("RAW MODEL OUTPUT:\n", raw_output)

try:
    # Clean model output (remove markdown if any)
    cleaned = raw_output.strip()
    cleaned = cleaned.replace("```json", "").replace("```", "").strip()

    # Extract JSON safely using regex
    match = re.search(r"\{.*\}", cleaned, re.DOTALL)

    if not match:
        raise ValueError("No JSON found in model output")

    # Convert JSON string into Python dictionary
    data = json.loads(match.group())

except Exception as e:
    print("JSON ERROR:", e)
    exit()

# Extract city from parsed JSON
city = data["city"]
print("CITY:", city)

# Get latitude and longitude of the city
coords = get_coordinates(city)

if not coords:
    print("City not found")
    exit()

lat, lon = coords
print("COORDINATES:", lat, lon)

# Fetch weather data
weather = get_weather(lat, lon)
print("WEATHER:", weather)

# Format final response
final_answer = f"""
Weather Report
City: {city}
Temperature: {weather['temperature_2m']}°C
Wind Speed: {weather['wind_speed_10m']} km/h
"""

print(final_answer)