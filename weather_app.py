

import requests

API_KEY = "YOUR_API_KEY"  # Replace with your OpenWeatherMap API key
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"

def get_weather(city):
    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric"
    }

    try:
        response = requests.get(BASE_URL, params=params)
        data = response.json()

        if response.status_code != 200:
            print("City not found. Please try again.")
            return

        temperature = data["main"]["temp"]
        humidity = data["main"]["humidity"]
        weather_desc = data["weather"][0]["description"]

        print("\n--- Weather Report ---")
        print(f"City: {city.title()}")
        print(f"Temperature: {temperature}°C")
        print(f"Humidity: {humidity}%")
        print(f"Condition: {weather_desc.title()}")

    except requests.exceptions.RequestException:
        print("Network error. Please check your internet connection.")

def main():
    while True:
        print("\n--- Weather App ---")
        city = input("Enter city name (or 'exit' to quit): ")

        if city.lower() == "exit":
            print("Exiting Weather App...")
            break

        get_weather(city)

if __name__ == "__main__":
    main()
