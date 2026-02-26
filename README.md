# Weather & Air Quality ETL Pipeline

## Overview
End-to-end ETL pipeline that:
- Extracts Weather & Air Quality data from OpenWeather API
- Transforms data using Python & Pandas
- Loads into Microsoft SQL Server
- Orchestrates daily runs via Apache Airflow

---

## Architecture
![Architecture](./architecturediagram.png)

---

## Tech Stack
Python | Pandas | SQL Server | Apache Airflow | OpenWeather API | Requests | PyODBC | SQLAlchemy

---

## Pipeline Flow
1. **Extract**: Fetch JSON data from OpenWeather API  
2. **Transform**: Clean, normalize, convert units  
3. **Load**: Insert into `weather_data` & `air_quality_data` tables  
4. **Orchestrate**: Airflow DAG schedules & monitors tasks  

---

## Database Tables
**weather_data:** city | temperature_celsius | humidity | description | datetime  
**air_quality_data:** city | aqi | pm2_5 | pm10 | datetime  

---

