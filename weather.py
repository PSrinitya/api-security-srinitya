import os
import requests
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Get API key securely
API_KEY = os.getenv("API_KEY")

BASE_URL = "http://api.openweathermap.org/data/2.5/weather"

def get_weather(city):
    # Do NOT log user location data
    # Logging city names can violate privacy laws like GDPR (data minimization principle)

    params = {
        "q": city,
        "appid": API_KEY
    }

    try:
        response = requests.get(BASE_URL, params=params)

        if response.status_code == 429:
            print("Error: Too many requests. Try again later.")
            return

        if response.status_code != 200:
            print("Error: Unable to fetch weather data.")
            return

        data = response.json()

        print("Weather:", data["weather"][0]["description"])
        print("Temperature:", data["main"]["temp"])

    except Exception as e:
        print("Something went wrong:", str(e))


city = input("Enter city name: ")
get_weather(city)