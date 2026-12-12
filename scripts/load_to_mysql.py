from sqlalchemy import create_engine, URL
from dotenv import load_dotenv
from pathlib import Path
import pandas as pd
import os

# =====================================
# 1. LOAD ENVIRONMENT VARIABLES
# =====================================

BASE_DIR = Path(__file__).resolve().parent.parent

load_dotenv(BASE_DIR / ".env")

mysql_password = os.getenv("MYSQL_PASSWORD")

if not mysql_password:
    raise ValueError("MySQL password not found!")

# =====================================
# 2. MYSQL CONNECTION
# =====================================

print("Connecting to MySQL...")

connection_url = URL.create(
    drivername="mysql+pymysql",
    username=os.getenv("MYSQL_USER"),
    password=mysql_password,
    host=os.getenv("MYSQL_HOST"),
    port=int(os.getenv("MYSQL_PORT", "3306")),
    database=os.getenv("MYSQL_DATABASE")
)

engine = create_engine(
    connection_url,
    pool_pre_ping=True
)

try:

    # =====================================
    # 3. TEST MYSQL CONNECTION
    # =====================================

    with engine.connect() as connection:
        print("MySQL Connection Successful!")

    # =====================================
    # 4. CSV FILE VALIDATION
    # =====================================

    file_path = BASE_DIR / "data/processed/final_sales_dataset.csv"

    if not file_path.exists():
        raise FileNotFoundError("Final sales dataset not found!")

    columns = pd.read_csv(file_path, nrows=0)

    print("\nCSV File Found!")
    print("Total Columns:", len(columns.columns))

    # =====================================
    # 5. LOAD DATA INTO STAGING TABLE
    # =====================================

    print("\nLoading Data into Staging Table...")

    csv_chunksize = 50000
    sql_chunksize = 5000

    total_rows = 0
    first_chunk = True

    for chunk in pd.read_csv(
        file_path,
        chunksize=csv_chunksize,
        low_memory=False,
        parse_dates=["order_date", "signup_date"]
    ):

        if chunk.empty:
            continue

        chunk.to_sql(
            name="sales_data_staging",
            con=engine,
            if_exists="replace" if first_chunk else "append",
            index=False,
            chunksize=sql_chunksize,
            method=None
        )

        total_rows += len(chunk)
        first_chunk = False

        print(f"Loaded {total_rows:,} records successfully!")

    if total_rows == 0:
        raise ValueError("CSV dataset is empty!")

    # =====================================
    # 6. VALIDATE STAGING TABLE
    # =====================================

    with engine.connect() as connection:

        result = connection.exec_driver_sql(
            "SELECT COUNT(*) FROM sales_data_staging"
        )

        staging_rows = result.scalar()

    print("\nTotal CSV Records:", total_rows)
    print("Total Staging Records:", staging_rows)

    if total_rows != staging_rows:
        raise ValueError("Record count mismatch!")

    print("Staging Table Validation Successful!")

    # =====================================
    # 7. SAFELY REPLACE MAIN TABLE
    # =====================================

    with engine.begin() as connection:

        connection.exec_driver_sql(
            "DROP TABLE IF EXISTS sales_data_backup"
        )

        connection.exec_driver_sql(
            """
            RENAME TABLE
                sales_data TO sales_data_backup,
                sales_data_staging TO sales_data
            """
        )

    print("\nMain Table Updated Successfully!")

    # =====================================
    # 8. FINAL VALIDATION
    # =====================================

    with engine.connect() as connection:

        result = connection.exec_driver_sql(
            "SELECT COUNT(*) FROM sales_data"
        )

        final_rows = result.scalar()

    if final_rows != total_rows:
        raise ValueError("Final table validation failed!")

    print("Final MySQL Records:", final_rows)

    print("\n================================")
    print("MYSQL DATA LOADING SUCCESSFUL!")
    print("================================")

# =====================================
# 9. ERROR HANDLING
# =====================================

except Exception as e:

    print("\nERROR OCCURRED:", e)
    raise

# =====================================
# 10. CLOSE MYSQL CONNECTION
# =====================================

finally:

    engine.dispose()
    print("\nMySQL Connection Closed.")