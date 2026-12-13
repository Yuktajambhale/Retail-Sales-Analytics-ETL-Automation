# RETAIL SALES ANALYTICS - CSV VALIDATION

import pandas as pd
from pathlib import Path

# =====================================
# 1. PROJECT DIRECTORIES
# =====================================

BASE_DIR = Path(__file__).resolve().parent.parent
RAW_DIR = BASE_DIR / "data" / "raw"
UPLOAD_DIR = BASE_DIR / "data" / "uploads"

UPLOAD_DIR.mkdir(parents=True, exist_ok=True)

# =====================================
# 2. REQUIRED COLUMNS
# =====================================

REQUIRED_COLUMNS = {

    "customers": [
        "customer_id", "customer_name", "email",
        "city", "state", "customer_segment",
        "signup_date", "is_active"
    ],

    "products": [
        "product_id", "product_name", "category",
        "subcategory", "brand", "unit_cost",
        "list_price", "supplier_region"
    ],

    "orders": [
        "order_id", "customer_id", "order_date",
        "order_status", "payment_method",
        "sales_channel", "shipping_city",
        "shipping_state"
    ],

    "order_items": [
        "order_item_id", "order_id", "product_id",
        "quantity", "unit_price", "discount_pct",
        "gross_amount", "discount_amount",
        "net_sales", "unit_cost", "total_cost",
        "profit"
    ]
}

# =====================================
# 3. PRIMARY KEY COLUMNS
# =====================================

PRIMARY_KEYS = {
    "customers": "customer_id",
    "products": "product_id",
    "orders": "order_id",
    "order_items": "order_item_id"
}

# =====================================
# 4. VALIDATE UPLOADED CSV
# =====================================

def validate_csv(file_path, dataset_type):

    if dataset_type not in REQUIRED_COLUMNS:
        raise ValueError("Invalid dataset type!")

    file_path = Path(file_path)

    if file_path.suffix.lower() != ".csv":
        raise ValueError("Only CSV files are allowed!")

    df = pd.read_csv(file_path, low_memory=False)

    if df.empty:
        raise ValueError("Uploaded CSV file is empty!")

    required = REQUIRED_COLUMNS[dataset_type]

    missing_columns = set(required) - set(df.columns)

    extra_columns = set(df.columns) - set(required)

    if missing_columns:
        raise ValueError(
            f"Missing columns: {sorted(missing_columns)}"
        )

    if extra_columns:
        raise ValueError(
            f"Unexpected columns: {sorted(extra_columns)}"
        )

    df = df[required]

    if df.isnull().any().any():
        raise ValueError("Missing values found in CSV!")

    if df.duplicated().any():
        raise ValueError("Duplicate records found!")

    primary_key = PRIMARY_KEYS[dataset_type]

    if df[primary_key].duplicated().any():
        raise ValueError(
            f"Duplicate {primary_key} found!"
        )

    print(f"{dataset_type} CSV validation successful!")

    return df


# =====================================
# 5. MERGE EXISTING AND NEW DATA
# =====================================

def prepare_dataset(file_path, dataset_type):

    new_data = validate_csv(file_path, dataset_type)

    existing_data = pd.read_csv(
        RAW_DIR / f"{dataset_type}.csv",
        low_memory=False
    )

    primary_key = PRIMARY_KEYS[dataset_type]

    combined_data = pd.concat(
        [existing_data, new_data],
        ignore_index=True
    )

    if combined_data[primary_key].duplicated().any():
        raise ValueError(
            f"Duplicate {primary_key} found in combined data!"
        )

    print("Existing Records:", len(existing_data))
    print("New Records:", len(new_data))
    print("Total Records:", len(combined_data))

    return combined_data


# =====================================
# 6. FOREIGN KEY VALIDATION
# =====================================

def validate_relationships(datasets):

    customers = datasets["customers"]
    products = datasets["products"]
    orders = datasets["orders"]
    order_items = datasets["order_items"]

    if not orders["customer_id"].isin(
        customers["customer_id"]
    ).all():

        raise ValueError("Invalid customer ID found!")

    if not order_items["order_id"].isin(
        orders["order_id"]
    ).all():

        raise ValueError("Invalid order ID found!")

    if not order_items["product_id"].isin(
        products["product_id"]
    ).all():

        raise ValueError("Invalid product ID found!")

    print("All dataset relationships validated!")

    return True


# =====================================
# 7. VALIDATION MODULE READY
# =====================================

if __name__ == "__main__":

    print("================================")
    print("CSV VALIDATION MODULE READY!")
    print("================================")