from extract import extract_air_quality_data,extract_weather_data
from transform import transform_air_quality_data,transform_weather_data
from load import load_to_sql
import pandas as pd
from datetime import datetime,timezone

cities=[
    {"city":"karachi","lat":24.8546842,"lon":67.0207055},
    {"city":"lahore","lat":31.5656822,"lon":74.3141829},
    {"city":"peshawar","lat":34.0123846,"lon":71.5787458},
    {"city":"quetta","lat":30.1957677,"lon":67.0172447}
]
key="3228f9dc2300fb2f7d4f7c7b8e299373"

def run_pipeline(run_timestamp):
    weather_df=[]
    air_quality_df=[]
    for city in cities:
        weather_extract=extract_weather_data(city,key)
        air_quality_extract=extract_air_quality_data(city,key)

        if weather_extract:
            weather_transform=transform_weather_data(weather_extract,run_timestamp)
            weather_df.append(weather_transform)

        if air_quality_extract:
            air_transform=transform_air_quality_data(air_quality_extract,city["city"],run_timestamp)
            air_quality_df.append(air_transform)

    if weather_df:
        final_weather_df=pd.concat(weather_df,ignore_index=True)
        
        load_to_sql(final_weather_df,"weatherdata")
    if air_quality_df:
        final_air_df=pd.concat(air_quality_df,ignore_index=True)
        final_air_df.drop_duplicates(subset=["city", "extracted_at"], inplace=True)
        load_to_sql(final_air_df,"airquality")
if __name__=="__main__":
     from datetime import datetime, timezone
     run_pipeline(datetime.now(timezone.utc))
 


