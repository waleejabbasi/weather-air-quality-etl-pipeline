from airflow.sdk import dag,task
from pendulum import datetime
import sys
sys.path.insert(0, "/opt/airflow/weatherproject")  # <- add folder containing main.py

from main import run_pipeline

@dag(
  dag_id="weather_dag",
  start_date=datetime(year=2026,month=2,day=23,tz="Asia/Karachi"),
  schedule="@daily",
  is_paused_upon_creation=False
 )

def weather_dag():
    @task.python
    def start_pipeline():
        from datetime import datetime, timezone
        run_timestamp = datetime.now(timezone.utc)  # <- generate **new timestamp per run**
        run_pipeline(run_timestamp)

    start_pipeline()

weather_dag()
    
