import requests

def extract_weather_data(weather_dict,api_key):
    lat=weather_dict["lat"]
    lon=weather_dict["lon"]
    url=f"https://api.openweathermap.org/data/2.5/weather?lat={lat}&lon={lon}&appid={api_key}&units=metric"
    try:
        response=requests.get(url)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"Failed to fetch data from air quality api due to {weather_dict['city']} : {e}")
        return None

def extract_air_quality_data(weather_dict,api_key):
    lat=weather_dict["lat"]
    lon=weather_dict["lon"]
    url=f"http://api.openweathermap.org/data/2.5/air_pollution?lat={lat}&lon={lon}&appid={api_key}"
    try:
        response=requests.get(url)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"Weather API failed for city : {weather_dict['city']}:{e}")
        return None
    

