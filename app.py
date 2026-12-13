# RETAIL SALES ANALYTICS - FLASK APPLICATION

from flask import Flask, render_template, request, jsonify
from pathlib import Path
from uuid import uuid4
from filelock import Timeout
from werkzeug.utils import secure_filename
import shutil
import time

from scripts.process_upload import process_upload
from scripts.validate_upload import REQUIRED_COLUMNS
from scripts.manual_order import create_manual_order

from scripts.execution_history import (
    save_execution_history,
    get_execution_history
)


# =====================================
# 1. FLASK APPLICATION SETUP
# =====================================

app = Flask(__name__)

BASE_DIR = Path(__file__).resolve().parent

UPLOAD_DIR = BASE_DIR / "data" / "uploads"

UPLOAD_DIR.mkdir(parents=True, exist_ok=True)

app.config["MAX_CONTENT_LENGTH"] = 500 * 1024 * 1024


# =====================================
# 2. SAFE EXECUTION HISTORY
# =====================================

def record_history(
    execution_type,
    status,
    total_records=0,
    execution_time=0,
    message=""
):

    try:

        save_execution_history(
            execution_type=execution_type,
            status=status,
            total_records=total_records,
            execution_time=execution_time,
            message=message
        )

    except Exception:

        app.logger.exception(
            "Unable to save execution history"
        )


# =====================================
# 3. FAILED EXECUTION RESPONSE
# =====================================

def failed_response(
    execution_type,
    message,
    start_time,
    status_code
):

    execution_time = (
        time.perf_counter() - start_time
    ) / 60

    record_history(
        execution_type=execution_type,
        status="Failed",
        total_records=None,
        execution_time=execution_time,
        message=message
    )

    return jsonify({
        "status": "Failed",
        "message": message
    }), status_code


# =====================================
# 4. HOME PAGE
# =====================================

@app.route("/")
def home():

    return render_template("index.html")


# =====================================
# 5. CSV UPLOAD API
# =====================================

@app.route("/upload", methods=["POST"])
def upload_csv():

    start_time = time.perf_counter()

    dataset_type = request.form.get("dataset_type")

    files = request.files.getlist("files")

    if not files or not any(
        file.filename for file in files
    ):

        return failed_response(
            "CSV Upload",
            "Please select CSV files!",
            start_time,
            400
        )

    if dataset_type not in ["all", *REQUIRED_COLUMNS]:

        return failed_response(
            "CSV Upload",
            "Invalid dataset type!",
            start_time,
            400
        )

    upload_folder = UPLOAD_DIR / uuid4().hex

    uploaded_files = {}

    try:

        upload_folder.mkdir(
            parents=True,
            exist_ok=False
        )

        # =====================================
        # 6. VALIDATE AND SAVE FILES
        # =====================================

        for file in files:

            filename = secure_filename(file.filename)

            if not filename.lower().endswith(".csv"):

                raise ValueError(
                    "Only CSV files are allowed!"
                )

            if dataset_type == "all":

                current_type = Path(
                    filename
                ).stem.lower()

            else:

                current_type = dataset_type

            if current_type not in REQUIRED_COLUMNS:

                raise ValueError(
                    f"Invalid dataset: {filename}"
                )

            if current_type in uploaded_files:

                raise ValueError(
                    f"Multiple files for {current_type}!"
                )

            file_path = (
                upload_folder / f"{current_type}.csv"
            )

            file.save(file_path)

            uploaded_files[current_type] = file_path

        if dataset_type == "all":

            if set(uploaded_files) != set(
                REQUIRED_COLUMNS
            ):

                raise ValueError(
                    "Please upload all four CSV files!"
                )

        # =====================================
        # 7. EXECUTE AUTOMATION PIPELINE
        # =====================================

        result = process_upload(uploaded_files)

        # =====================================
        # 8. SAVE SUCCESS HISTORY
        # =====================================

        record_history(
            execution_type="CSV Upload",
            status="Success",
            total_records=result["total_records"],
            execution_time=result["execution_time"],
            message="Automation completed successfully!"
        )

        # =====================================
        # 9. RETURN SUCCESS RESPONSE
        # =====================================

        return jsonify({
            "status": "Success",
            "message": "Automation completed successfully!",
            "total_records": result["total_records"],
            "execution_time": result["execution_time"],
            "timestamp": result["timestamp"]
        })

    # =====================================
    # 10. CSV UPLOAD ERROR HANDLING
    # =====================================

    except Timeout:

        return failed_response(
            "CSV Upload",
            "Pipeline is already running. Try again later.",
            start_time,
            409
        )

    except ValueError as e:

        return failed_response(
            "CSV Upload",
            str(e),
            start_time,
            400
        )

    except Exception:

        app.logger.exception(
            "Upload processing failed"
        )

        return failed_response(
            "CSV Upload",
            "Processing failed. Check pipeline logs and database status.",
            start_time,
            500
        )

    finally:

        shutil.rmtree(
            upload_folder,
            ignore_errors=True
        )


# =====================================
# 11. MANUAL ORDER ENTRY API
# =====================================

@app.route("/manual-order", methods=["POST"])
def manual_order():

    start_time = time.perf_counter()

    try:

        # Receive order details

        order_data = request.form.to_dict()

        # Execute manual order automation

        result = create_manual_order(order_data)

        # Save execution history

        record_history(
            execution_type="Manual Order",
            status="Success",
            total_records=result["total_records"],
            execution_time=result["execution_time"],
            message=(
                f"Order ID {result['order_id']} "
                "added successfully!"
            )
        )

        # Return success response

        return jsonify({
            "status": "Success",
            "message": "Manual order added successfully!",
            "order_id": result["order_id"],
            "order_item_id": result["order_item_id"],
            "net_sales": result["net_sales"],
            "profit": result["profit"],
            "total_records": result["total_records"],
            "execution_time": result["execution_time"],
            "timestamp": result["timestamp"]
        })

    # =====================================
    # 12. MANUAL ORDER ERROR HANDLING
    # =====================================

    except Timeout:

        return failed_response(
            "Manual Order",
            "Pipeline is already running. Try again later.",
            start_time,
            409
        )

    except (ValueError, KeyError, ArithmeticError) as e:

        return failed_response(
            "Manual Order",
            f"Invalid order details: {e}",
            start_time,
            400
        )

    except Exception:

        app.logger.exception(
            "Manual order processing failed"
        )

        return failed_response(
            "Manual Order",
            "Order processing failed. Check pipeline logs and database status.",
            start_time,
            500
        )


# =====================================
# 13. EXECUTION HISTORY API
# =====================================

@app.route("/history", methods=["GET"])
def execution_history():

    try:

        history = get_execution_history()

        return jsonify({
            "status": "Success",
            "history": history
        })

    except Exception:

        app.logger.exception(
            "Unable to retrieve execution history"
        )

        return jsonify({
            "status": "Failed",
            "message": "Unable to retrieve execution history!"
        }), 500


# =====================================
# 14. FILE SIZE ERROR
# =====================================

@app.errorhandler(413)
def file_too_large(error):

    return jsonify({
        "status": "Failed",
        "message": "Upload exceeds the 500 MB limit!"
    }), 413


# =====================================
# 15. RUN FLASK APPLICATION
# =====================================

if __name__ == "__main__":

    app.run(
        host="127.0.0.1",
        port=5001,
        debug=False
    )