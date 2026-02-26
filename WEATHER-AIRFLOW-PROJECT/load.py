import pandas as pd
from sqlalchemy import create_engine

def load_to_sql(df,table):
    server="host.docker.internal"
    database="WEATHERDB"
    uid="sa"
    pwd="2022F-BSE-123"
    connection_string = (
    f"mssql+pyodbc://{uid}:{pwd}@{server}/{database}"
    "?driver=ODBC+Driver+18+for+SQL+Server"
    "&TrustServerCertificate=yes"
)
    engine=create_engine(connection_string)
    try:
        df.to_sql(
            name=table,
            con=engine,
            if_exists="append",
            index=False

        )
        print(f"Data loaded succesfully in table {table}")
    except Exception as e:
        print(f"loading data failed {e}")