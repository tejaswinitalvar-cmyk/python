# Weather Information App using python programming language 

import requests

print("Welcome to Weather App!")

city = input("Enter city name: ")

api_key = "YOUR_API_KEY"

url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"

try:
    response = requests.get(url, timeout=10)
    data = response.json()

    if response.status_code == 200:
        print("\n--- Weather Report ---")
        print("City:", data["name"])
        print("Temperature:", data["main"]["temp"], "°C")
        print("Humidity:", data["main"]["humidity"], "%")
        print("Weather:", data["weather"][0]["description"])
    else:
        print("City not found or API error:", data.get("message"))

except requests.exceptions.RequestException:
    print("Unable to connect to weather service!")
  
