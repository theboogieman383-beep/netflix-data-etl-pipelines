import sqlalchemy as sa
from urllib.parse import quote_plus

connection_string = (
    "DRIVER={ODBC Driver 18 for SQL Server};"
    "SERVER=localhost;"
    "DATABASE=NetflixDB;"
    "Trusted_Connection=yes;"
    "TrustServerCertificate=yes;"
)

engine = sa.create_engine(
    "mssql+pyodbc:///?odbc_connect="
    + quote_plus(connection_string)
)

with engine.connect() as connection:
    result = connection.execute(
        sa.text("SELECT DB_NAME()")
    )

    print("Connected successfully!")
    print("Database:", result.fetchone()[0])
