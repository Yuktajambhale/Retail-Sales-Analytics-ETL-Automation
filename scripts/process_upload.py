# RETAIL SALES ANALYTICS - UPLOAD PROCESSING

import pandas as pd
import shutil
import time
from pathlib import Path
from datetime import datetime
from filelock import FileLock

from scripts.validate_upload import (
    prepare_dataset,
    validate_relationships,
    REQUIRED_COLUMNS
)

from scripts.run_pipeline import run_pipeline

# =====================================
# 1. PROJECT DIRECTORIES
# =====================================

BASE_DIR = Path(__file__).resolve().parent.parent

RAW_DIR = BASE_DIR / "data" / "raw"
PROCESSED_DIR = BASE_DIR / "data" / "processed"
BACKUP_DIR = BASE_DIR / "data" / "backup"
LOCK_FILE = BASE_DIR / "logs" / "pipeline.lock"

BACKUP_DIR.mkdir(parents=True, exist_ok=True)

# =====================================
# 2. PROCESS UPLOADED DATASETS
# =====================================

def process_upload(uploaded_files):

    start_time = time.time()

    if not uploaded_files:
        raise ValueError("No files uploaded!")

    if not set(uploaded_files).issubset(REQUIRED_COLUMNS):
        raise ValueError("Invalid dataset type!")

    with FileLock(str(LOCK_FILE), timeout=0):

        print("Upload Processing Started!")

        datasets = {}

        # =====================================
        # 3. VALIDATE AND MERGE DATASETS
        # =====================================

        for dataset_type in REQUIRED_COLUMNS:

            if dataset_type in uploaded_files:

                datasets[dataset_type] = prepare_dataset(
                    uploaded_files[dataset_type],
                    dataset_type
                )

            else:

                datasets[dataset_type] = pd.read_csv(
                    RAW_DIR / f"{dataset_type}.csv",
                    low_memory=False
                )

        # =====================================
        # 4. VALIDATE RELATIONSHIPS
        # =====================================

        validate_relationships(datasets)

        print("All datasets validated successfully!")

        # =====================================
        # 5. CREATE BACKUP
        # =====================================

        timestamp = datetime.now().strftime(
            "%Y%m%d_%H%M%S_%f"
        )

        current_backup = BACKUP_DIR / timestamp

        current_backup.mkdir(
            parents=True,
            exist_ok=False
        )

        shutil.copytree(
            RAW_DIR,
            current_backup / "raw"
        )

        shutil.copytree(
            PROCESSED_DIR,
            current_backup / "processed"
        )

        print("Existing datasets backed up successfully!")

        # =====================================
        # 6. SAVE UPDATED RAW DATA
        # =====================================

        pipeline_started = False

        try:

            for dataset_type in uploaded_files:

                destination = (
                    RAW_DIR / f"{dataset_type}.csv"
                )

                temporary_file = destination.with_suffix(
                    ".tmp"
                )

                datasets[dataset_type].to_csv(
                    temporary_file,
                    index=False
                )

                temporary_file.replace(destination)

            print("Raw datasets updated successfully!")

            total_records = len(datasets["order_items"])

            del datasets

            # =====================================
            # 7. RUN AUTOMATED PIPELINE
            # =====================================

            print("Starting Automated ETL Pipeline...")

            pipeline_started = True

            run_pipeline()

            execution_time = round(
                (time.time() - start_time) / 60,
                2
            )

            # =====================================
            # 8. RETURN EXECUTION RESULT
            # =====================================

            return {
                "status": "Success",
                "total_records": total_records,
                "execution_time": execution_time,
                "timestamp": datetime.now().strftime(
                    "%Y-%m-%d %H:%M:%S"
                )
            }

        # =====================================
        # 9. ERROR HANDLING AND RECOVERY
        # =====================================

        except Exception as e:

            print("Upload Processing Failed:", e)

            shutil.copytree(
                current_backup / "raw",
                RAW_DIR,
                dirs_exist_ok=True
            )

            shutil.copytree(
                current_backup / "processed",
                PROCESSED_DIR,
                dirs_exist_ok=True
            )

            print("Original CSV datasets restored!")

            if pipeline_started:

                raise RuntimeError(
                    "CSV files restored. Verify MySQL "
                    "table status before retrying."
                ) from e

            raise


# =====================================
# 10. MODULE READY
# =====================================

if __name__ == "__main__":

    print("================================")
    print("UPLOAD PROCESSING MODULE READY!")
    print("================================")