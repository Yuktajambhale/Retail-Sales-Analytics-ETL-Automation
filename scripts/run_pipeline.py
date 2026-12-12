import subprocess
import sys
import logging
import time
from pathlib import Path

# =====================================
# 1. PROJECT DIRECTORY
# =====================================

BASE_DIR = Path(__file__).resolve().parent.parent

LOG_DIR = BASE_DIR / "logs"
LOG_DIR.mkdir(exist_ok=True)

LOG_FILE = LOG_DIR / "pipeline.log"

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
# 3. START AUTOMATION
# =====================================

start_time = time.time()

logging.info("================================")
logging.info("RETAIL SALES AUTOMATION STARTED")
logging.info("================================")

try:

    # =====================================
    # 4. EXECUTE ETL PIPELINE
    # =====================================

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

    # =====================================
    # 5. EXECUTE MYSQL LOADING
    # =====================================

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

    # =====================================
    # 6. TOTAL EXECUTION TIME
    # =====================================

    end_time = time.time()

    execution_time = round(
        (end_time - start_time) / 60, 2
    )

    logging.info(
        f"Total Execution Time: {execution_time} minutes"
    )

    logging.info("================================")
    logging.info("AUTOMATION COMPLETED SUCCESSFULLY!")
    logging.info("================================")

# =====================================
# 7. ERROR HANDLING
# =====================================

except Exception:

    logging.exception("Pipeline Failed!")
    sys.exit(1)