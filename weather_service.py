import requests
from datetime import datetime

def geocode_city(city: str, country: str):
    url = f"https://nominatim.openstreetmap.org/search?city={city}&country={country}&format=json"
    response = requests.get(url, headers={"User-Agent": "weather-tracker-bot"})
    data = response.json()
    if not data:
        raise ValueError("City not found.")
    latitude = float(data[0]['lat'])
    longitude = float(data[0]['lon'])
    return latitude, longitude

def fetch_weather(latitude: float, longitude: float):
    url = f"https://api.open-meteo.com/v1/forecast?latitude={latitude}&longitude={longitude}&current_weather=true"
    response = requests.get(url)
    data = response.json()
    if 'current_weather' not in data:
        raise ValueError("Weather data not found.")
    temp_c = data['current_weather']['temperature']
    wind_speed = data['current_weather']['windspeed']
    obs_time = datetime.fromisoformat(data['current_weather']['time'])
    return temp_c, wind_speed, obs_time

def get_weather_data(city: str, country: str):
    lat, lon = geocode_city(city, country)
    temp_c, wind_speed, obs_time = fetch_weather(lat, lon)
    return {
        "city": city,
        "country": country,
        "latitude": lat,
        "longitude": lon,
        "temperature_c": temp_c,
        "windspeed_kmh": wind_speed,
        "observation_time": obs_time,
    }
