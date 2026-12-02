import boto3
import pandas as pd
from io import BytesIO
import sqlalchemy as sa
from urllib.parse import quote_plus

# ==========================================
# S3 CONFIGURATION
# ==========================================

BUCKET_NAME = "netflix-raw-data-project"
S3_KEY = "raw/netflix/netflix_raw_data.csv"


# ==========================================
# FETCH CSV FROM S3
# ==========================================

print("1. Connecting to S3...")

s3 = boto3.client("s3")

response = s3.get_object(
    Bucket=BUCKET_NAME,
    Key=S3_KEY
)

print("2. CSV downloaded from S3")


# ==========================================
# CONVERT CSV TO DATAFRAME
# ==========================================

df = pd.read_csv(
    BytesIO(response["Body"].read())
)

print("3. CSV converted to DataFrame")

print("Number of rows:", len(df))
print("Number of columns:", len(df.columns))

print("\nColumns:")
print(df.columns.tolist())

print("\nFirst 5 rows:")
print(df.head())

connection_string = (
    "DRIVER={ODBC Driver 18 for SQL Server};"
    "SERVER=localhost;"
    "DATABASE=NetflixDB;"
    "Trusted_Connection=yes;"
    "TrustServerCertificate=yes;"
)

engine = sa.create_engine(
    "mssql+pyodbc:///?odbc_connect="
    + quote_plus(connection_string),
    fast_executemany=True
)

print("Loading data into SQL Server...")

df.to_sql(
    name="netflix_titles",
    con=engine,
    schema="dbo",
    if_exists="append",
    index=False
)

print("Data loaded successfully!")