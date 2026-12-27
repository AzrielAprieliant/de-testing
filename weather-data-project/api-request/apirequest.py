import requests as request

api_url = "https://api.apilayer.net/weatherstack/current"
params = {
    "access_key": "36a6e1b43647ed1a519aa3c8251911a0",
    "query": "New York"
}

def fetch_data():
    try:
        response = request.get(api_url, params=params)
        response.raise_for_status()
        print("API rquest berhasil")
        return response.json()
    except request.excaptios.RequestException as e:
        print(f"API request gagal {e}")
        raise

def mock_fetch_data():
    return {'request': {'type': 'City', 'query': 'New York, United States of America', 'language': 'en', 'unit': 'm'}, 'location': {'name': 'New York', 'country': 'United States of America', 'region': 'New York', 'lat': '40.714', 'lon': '-74.006', 'timezone_id': 'America/New_York', 'localtime': '2026-12-18 00:30', 'localtime_epoch': 1797553800, 'utc_offset': '-5.0'}, 'current': {'observation_time': '05:30 AM', 'temperature': 2, 'weather_code': 149, 'weather_icons': ['https://cdn.worldweatheronline.com/images/wsymbols01_png_64/wsymbol_0006_mist.png'], 'weather_descriptions': ['Smoky haze'], 'astro': {'sunrise': '07:15 AM', 'sunset': '04:30 PM', 'moonrise': '12:21 PM', 'moonset': '12:55 AM', 'moon_phase': 'Waxing Gibbous', 'moon_illumination': 58}, 'air_quality': {'co': '509', 'no2': '59.4', 'o3': '0', 'so2': '3.9', 'pm2_5': '36', 'pm10': '36.8', 'us-epa-index': '2', 'gb-defra-index': '2'}, 'wind_speed': 4, 'wind_degree': 203, 'wind_dir': 'SSW', 'pressure': 1018, 'precip': 0, 'humidity': 73, 'cloudcover': 50, 'feelslike': -1, 'uv_index': 0, 'visibility': 10, 'is_day': 'no'}}