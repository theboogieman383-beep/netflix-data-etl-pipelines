import boto3
import pandas as pd
import sqlalchemy as sa

from io import BytesIO
from urllib.parse import quote_plus
from sqlalchemy import create_engine


# ==========================================
# AWS S3
# ==========================================

BUCKET_NAME = "netflix-raw-data-project"
S3_KEY = "raw/netflix/netflix_raw_data.csv"


# ==========================================
# Fetch CSV from S3
# ==========================================

print("Fetching data from S3...")

s3 = boto3.client("s3")

response = s3.get_object(
    Bucket=BUCKET_NAME,
    Key=S3_KEY
)

df = pd.read_csv(
    BytesIO(response["Body"].read())
)

print("Rows:", len(df))
print("Columns:", df.columns.tolist())

print(df.head())


# ==========================================
# SQL Server connection
# ==========================================

connection_string = (
    "DRIVER={ODBC Driver 18 for SQL Server};"
    "SERVER=localhost;"
    "DATABASE=NetflixDB;"
    "Trusted_Connection=yes;"
    "TrustServerCertificate=yes;"
)

engine = create_engine(
    "mssql+pyodbc:///?odbc_connect="
    + quote_plus(connection_string),
    fast_executemany=True
)


# ==========================================
# Test SQL Server connection
# ==========================================

with engine.connect() as connection:

    result = connection.execute(
        sa.text("SELECT DB_NAME()")
    )

    print("Connected successfully!")
    print("Database:", result.fetchone()[0])



# ==========================================
# Load data into SQL Server
# ==========================================

print("Loading data into SQL Server...")

df.to_sql(
    "netflix_raw_data",
    con=engine,
    schema="dbo",
    if_exists="append",
    index=False
)

print("Data loaded successfully!")

# ==========================================
# Cleanup the data (Transformation)
# ==========================================

# print(df[df.show_id=="s5023"])