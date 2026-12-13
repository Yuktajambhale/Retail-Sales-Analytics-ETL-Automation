# RETAIL SALES ANALYTICS - AUTOMATION

# Importing required libraries
import subprocess
import sys
import time
import logging
from pathlib import Path
from filelock import FileLock, Timeout


# =====================================
# 1. PROJECT DIRECTORY
# =====================================

BASE_DIR = Path(__file__).resolve().parent.parent

LOG_DIR = BASE_DIR / "logs"
LOG_DIR.mkdir(exist_ok=True)

LOG_FILE = LOG_DIR / "pipeline.log"

LOCK_FILE = LOG_DIR / "pipeline.lock"


# =====================================
# 2. LOGGING CONFIGURATION
# =====================================

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
    handlers=[
        logging.FileHandler(LOG_FILE, encoding="utf-8"),
        logging.StreamHandler()
    ]
)


# =====================================
# 3. AUTOMATION FUNCTION
# =====================================

def run_pipeline():

    start_time = time.time()

    logging.info("================================")
    logging.info("RETAIL SALES AUTOMATION STARTED")
    logging.info("================================")

    # Execute ETL Pipeline

    logging.info("Running ETL Pipeline...")

    subprocess.run(
        [
            sys.executable,
            str(BASE_DIR / "scripts/etl_pipeline.py")
        ],
        cwd=BASE_DIR,
        check=True
    )

    logging.info("ETL Pipeline Completed Successfully!")

    # Execute MySQL Loading

    logging.info("Loading Data into MySQL...")

    subprocess.run(
        [
            sys.executable,
            str(BASE_DIR / "scripts/load_to_mysql.py")
        ],
        cwd=BASE_DIR,
        check=True
    )

    logging.info("MySQL Data Loading Completed Successfully!")

    # Calculate Execution Time

    execution_time = round(
        (time.time() - start_time) / 60, 2
    )

    logging.info(
        f"Total Execution Time: {execution_time} minutes"
    )

    logging.info("================================")
    logging.info("AUTOMATION COMPLETED SUCCESSFULLY!")
    logging.info("================================")

    return execution_time


# =====================================
# 4. PIPELINE LOCK AND ERROR HANDLING
# =====================================

if __name__ == "__main__":

    try:

        with FileLock(str(LOCK_FILE), timeout=0):

            run_pipeline()

    except Timeout:

        logging.warning(
            "Another pipeline is already running!"
        )

        sys.exit(2)

    except Exception:

        logging.exception("Pipeline Failed!")

        sys.exit(1)