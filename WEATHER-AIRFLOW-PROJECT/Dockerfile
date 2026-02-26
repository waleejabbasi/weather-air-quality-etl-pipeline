FROM apache/airflow:3.1.7

USER root

# Install system dependencies
RUN apt-get update && apt-get install -y \
    curl gnupg2 apt-transport-https sudo unixodbc-dev && \
    apt-get clean && rm -rf /var/lib/apt/lists/*

# Add Microsoft repo and key
RUN curl -sSL https://packages.microsoft.com/keys/microsoft.asc | gpg --dearmor > /etc/apt/trusted.gpg.d/microsoft.gpg
RUN curl -sSL https://packages.microsoft.com/config/ubuntu/22.04/prod.list > /etc/apt/sources.list.d/mssql-release.list

# Install SQL Server ODBC driver and tools
RUN apt-get update && ACCEPT_EULA=Y apt-get install -y msodbcsql17 mssql-tools && \
    apt-get clean && rm -rf /var/lib/apt/lists/*

# Install pyodbc as airflow user
USER airflow
RUN pip install --user pyodbc

# Switch back to airflow user
USER airflow