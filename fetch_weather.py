import requests
import csv
from datetime import datetime
import os

URL = "https://api.open-meteo.com/v1/forecast"

# A list of dictionaries holding the cities we want to track
CITIES = [
    {"name": "Nagpur", "latitude": 21.1458, "longitude": 79.0882},
    {"name": "Chandrapur", "latitude": 19.9615, "longitude": 79.2961},
    {"name": "Mumbai", "latitude": 19.0760, "longitude": 72.8777}
]

def fetch_and_log_weather():
    file_exists = os.path.isfile("weather_log.csv")
    
    # Open the CSV once outside the loop (better performance)
    with open("weather_log.csv", mode="a", newline="") as file:
        writer = csv.writer(file)
        if not file_exists:
            writer.writerow(["timestamp", "city", "temperature_c", "humidity_pct", "wind_kmh"])
        
        for city in CITIES:
            params = {
                "latitude": city["latitude"],
                "longitude": city["longitude"],
                "current": "temperature_2m,relative_humidity_2m,wind_speed_10m"
            }
            
            try:
                response = requests.get(URL, params=params, timeout=10)
                response.raise_for_status()
                
                data = response.json()
                current = data["current"]
                
                timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                temp = current["temperature_2m"]
                humidity = current["relative_humidity_2m"]
                wind = current["wind_speed_10m"]
                
                print(f"[{timestamp}] {city['name']}: {temp}°C | Humidity: {humidity}% | Wind: {wind} km/h")
                writer.writerow([timestamp, city["name"], temp, humidity, wind])
                
            except requests.exceptions.RequestException as e:
                print(f"API Request failed for {city['name']}: {e}")
            except KeyError as e:
                print(f"Unexpected JSON structure for {city['name']}, missing key: {e}")

if __name__ == "__main__":
    fetch_and_log_weather()