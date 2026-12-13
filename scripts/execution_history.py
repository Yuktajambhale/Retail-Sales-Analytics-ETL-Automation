# EXECUTION HISTORY MANAGEMENT

# Importing required libraries
import json
from pathlib import Path
from datetime import datetime
from filelock import FileLock

# Setting project directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Setting history file location
LOG_DIR = BASE_DIR / "logs"
LOG_DIR.mkdir(parents=True, exist_ok=True)

HISTORY_FILE = LOG_DIR / "execution_history.json"
HISTORY_LOCK = FileLock(str(HISTORY_FILE) + ".lock")


# Reading execution history
def get_execution_history():

    with HISTORY_LOCK:

        if not HISTORY_FILE.exists():
            return []

        with open(HISTORY_FILE, "r", encoding="utf-8") as file:
            return json.load(file)


# Saving execution history
def save_execution_history(
    execution_type,
    status,
    total_records=0,
    execution_time=0,
    message=""
):

    record = {
        "timestamp": datetime.now().strftime(
            "%Y-%m-%d %H:%M:%S"
        ),
        "execution_type": execution_type,
        "status": status,
        "total_records": total_records,
        "execution_time": round(execution_time, 2),
        "message": message
    }

    with HISTORY_LOCK:

        history = []

        if HISTORY_FILE.exists():

            with open(
                HISTORY_FILE, "r", encoding="utf-8"
            ) as file:

                history = json.load(file)

        # Adding latest execution at the top
        history.insert(0, record)

        # Saving execution history safely
        temp_file = HISTORY_FILE.with_suffix(".tmp")

        with open(
            temp_file, "w", encoding="utf-8"
        ) as file:

            json.dump(history, file, indent=4)

        temp_file.replace(HISTORY_FILE)

    return record


# Checking script
if __name__ == "__main__":

    print("Execution History Module Ready!")