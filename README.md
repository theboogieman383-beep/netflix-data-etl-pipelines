# Netflix CSV ETL: Amazon S3 to Microsoft SQL Server

A Python batch ETL project that reads a Netflix titles CSV object from Amazon S3, loads it into a Pandas DataFrame, and appends rows to Microsoft SQL Server using SQLAlchemy and the Microsoft ODBC driver.

## Architecture

```mermaid
flowchart LR
    A[(Amazon S3 bucket)] -->|GetObject: CSV| B[Python + Boto3]
    B --> C[Pandas DataFrame]
    C --> D[SQLAlchemy + pyodbc]
    D --> E[(Microsoft SQL Server / NetflixDB)]
```

## Technology stack

- Python
- Amazon S3 and Boto3
- Pandas
- SQLAlchemy and pyodbc
- Microsoft SQL Server and ODBC Driver 18
- CSV

## Scripts

| File | Purpose |
|---|---|
| `netflix-data-etl.py` | Downloads `raw/netflix/netflix_raw_data.csv` from the `netflix-raw-data-project` bucket and appends rows to `dbo.netflix_raw_data`. |
| `sql-netflix-demo.py` | Tests the local SQL Server connection and prints the connected database name. |
| `test_etl.py` | Runs a second S3-to-SQL Server load targeting `dbo.netflix_titles`; despite its filename, it is not a conventional automated test suite. |

## Prerequisites

- Python 3.x (the source archive does not pin a Python version)
- AWS credentials with read access to the bucket and object, configured through the AWS SDK default credential chain
- Microsoft SQL Server with a database named `NetflixDB`
- Microsoft ODBC Driver 18 for SQL Server
- Windows Integrated Authentication for the current connection string (`Trusted_Connection=yes`)

## Install and run

```bash
python -m venv .venv
# Windows PowerShell: .venv\Scripts\Activate.ps1
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt

# Verify the SQL Server connection
python sql-netflix-demo.py

# Run the main S3 -> Pandas -> SQL Server load
python netflix-data-etl.py
```

The main script currently uses these source settings:

- S3 bucket: `netflix-raw-data-project`
- S3 object key: `raw/netflix/netflix_raw_data.csv`
- SQL Server: `localhost`, database `NetflixDB`
- Destination table: `dbo.netflix_raw_data`

Change the constants or connection string in the script if your AWS object or SQL Server setup differs. The source CSV is read directly from S3 and is not included in this repository.

## Important behavior and limitations

- Both loading scripts use append mode. Repeated runs can insert duplicates unless the destination table has suitable keys or a deduplication step is added.
- The current connection uses Windows Integrated Authentication and trusts the server certificate. Adapt it for other environments.
- The scripts contain S3 bucket/key and local SQL Server connection settings in source code. Move environment-specific values into local configuration before reuse.
- No orchestration framework, Spark, dbt, or automated test suite is present in the submitted source.

## Security

The cleaned project excludes the original local `.venv` and any local credentials. Recreate the environment from `requirements.txt`. Never commit AWS credentials, database passwords, private keys, or populated local configuration files. See [SECURITY.md](SECURITY.md).
