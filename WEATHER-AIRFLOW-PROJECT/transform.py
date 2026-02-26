import pandas as pd
from datetime import datetime,timezone
def transform_weather_data(json_data,timestamp):
    data=[{
        "city":json_data["name"],
        "temp":json_data["main"]["temp"],
        "humidity":json_data["main"]["humidity"],
        "feels_like":json_data["main"]["feels_like"],
        "pressure":json_data["main"]["pressure"],
        "description":json_data["weather"][0]["description"],
        "extracted_at":timestamp

    }]
    df=pd.DataFrame(data)
    return df

def transform_air_quality_data(json_data,city_name,timestamp):
    components= json_data["list"][0]["components"]
    data=[{
        "city":city_name,
        "CO":components["co"],
        "NO":components["no"],
        "NO2":components["no2"],
        "O3":components["o3"],
        "SO2":components["so2"],
        "NH3":components["nh3"],
        "extracted_at":timestamp
    }]
    df=pd.DataFrame(data)
    return df