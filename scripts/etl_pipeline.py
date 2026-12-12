# RETAIL SALES ANALYTICS - ETL AUTOMATION

import pandas as pd
import numpy as np
from pathlib import Path

print("ETL Automation Started!")
print("Libraries imported successfully!")

# =====================================
# 1. PROJECT DIRECTORIES
# =====================================

BASE_DIR = Path(__file__).resolve().parent.parent

RAW_DIR = BASE_DIR / "data" / "raw"
PROCESSED_DIR = BASE_DIR / "data" / "processed"

PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

print("Project Paths Configured Successfully!")
print("Raw Data Path:", RAW_DIR)
print("Processed Data Path:", PROCESSED_DIR)

# =====================================
# 2. LOAD RAW DATASETS
# =====================================

def load_data():

    customers = pd.read_csv(RAW_DIR / "customers.csv")
    products = pd.read_csv(RAW_DIR / "products.csv")
    orders = pd.read_csv(RAW_DIR / "orders.csv")
    order_items = pd.read_csv(RAW_DIR / "order_items.csv")

    print("All raw datasets loaded successfully!")

    return customers, products, orders, order_items


customers, products, orders, order_items = load_data()

print("Customers:", customers.shape)
print("Products:", products.shape)
print("Orders:", orders.shape)
print("Order Items:", order_items.shape)

# =====================================
# 3. CHECK MISSING VALUES
# =====================================

def check_missing_values(customers, products, orders, order_items):

    print("\nMissing Values in Customers:")
    print(customers.isnull().sum().sum())

    print("\nMissing Values in Products:")
    print(products.isnull().sum().sum())

    print("\nMissing Values in Orders:")
    print(orders.isnull().sum().sum())

    print("\nMissing Values in Order Items:")
    print(order_items.isnull().sum().sum())


check_missing_values(customers, products, orders, order_items)

# =====================================
# 4. CHECK DUPLICATE RECORDS
# =====================================

def check_duplicates(customers, products, orders, order_items):

    print("\nDuplicate Records in Customers:")
    print(customers.duplicated().sum())

    print("\nDuplicate Records in Products:")
    print(products.duplicated().sum())

    print("\nDuplicate Records in Orders:")
    print(orders.duplicated().sum())

    print("\nDuplicate Records in Order Items:")
    print(order_items.duplicated().sum())


check_duplicates(customers, products, orders, order_items)

# =====================================
# 5. DATE CONVERSION
# =====================================

def convert_dates(customers, orders):

    customers["signup_date"] = pd.to_datetime(
        customers["signup_date"]
    )

    orders["order_date"] = pd.to_datetime(
        orders["order_date"]
    )

    print("\nDate columns converted successfully!")

    print("Customer Signup Date:", customers["signup_date"].dtype)
    print("Order Date:", orders["order_date"].dtype)


convert_dates(customers, orders)

# =====================================
# 6. SAVE CLEANED DATASETS
# =====================================

def save_cleaned_data(customers, products, orders, order_items):

    customers.to_csv(
        PROCESSED_DIR / "customers.csv",
        index=False
    )

    products.to_csv(
        PROCESSED_DIR / "products.csv",
        index=False
    )

    orders.to_csv(
        PROCESSED_DIR / "orders.csv",
        index=False
    )

    order_items.to_csv(
        PROCESSED_DIR / "order_items.csv",
        index=False
    )

    print("\nAll cleaned datasets saved successfully!")


save_cleaned_data(customers, products, orders, order_items)

# =====================================
# 7. MERGE ORDERS AND ORDER ITEMS
# =====================================

def merge_orders_items(orders, order_items):

    sales_data = pd.merge(
        orders,
        order_items,
        on="order_id",
        how="inner"
    )

    print("\nOrders and Order Items merged successfully!")
    print("Sales Dataset Shape:", sales_data.shape)

    return sales_data


sales_data = merge_orders_items(orders, order_items)

# =====================================
# 8. MERGE CUSTOMER DETAILS
# =====================================

def merge_customers(sales_data, customers):

    sales_data = pd.merge(
        sales_data,
        customers,
        on="customer_id",
        how="left"
    )

    print("\nCustomer details added successfully!")
    print("Updated Sales Dataset Shape:", sales_data.shape)

    return sales_data


sales_data = merge_customers(sales_data, customers)

# =====================================
# 9. MERGE PRODUCT DETAILS
# =====================================

def merge_products(sales_data, products):

    sales_data = pd.merge(
        sales_data,
        products,
        on="product_id",
        how="left"
    )

    print("\nProduct details added successfully!")
    print("Final Sales Dataset Shape:", sales_data.shape)

    return sales_data


sales_data = merge_products(sales_data, products)

# =====================================
# 10. RESOLVE DUPLICATE UNIT COST
# =====================================

def resolve_unit_cost_columns(sales_data):

    costs_match = sales_data["unit_cost_x"].equals(
        sales_data["unit_cost_y"]
    )

    print("\nUnit cost values match:", costs_match)

    if costs_match:

        sales_data = sales_data.drop(
            columns=["unit_cost_y"]
        )

        sales_data = sales_data.rename(
            columns={"unit_cost_x": "unit_cost"}
        )

        print("Duplicate unit cost column resolved successfully!")

    else:

        raise ValueError("Unit cost values do not match!")

    return sales_data


sales_data = resolve_unit_cost_columns(sales_data)

print("\nUpdated Sales Dataset Shape:", sales_data.shape)

# =====================================
# 11. DATE FEATURE ENGINEERING
# =====================================

def add_date_features(sales_data):

    sales_data["year"] = sales_data["order_date"].dt.year

    sales_data["month"] = sales_data["order_date"].dt.month

    sales_data["month_name"] = (
        sales_data["order_date"].dt.month_name()
    )

    sales_data["quarter"] = (
        sales_data["order_date"].dt.quarter
    )

    sales_data["year_month"] = (
        sales_data["order_date"].dt.to_period("M").astype(str)
    )

    print("\nDate features added successfully!")

    return sales_data


sales_data = add_date_features(sales_data)

print("\nUpdated Sales Dataset Shape:", sales_data.shape)

print("\nNew Date Columns:")

print(
    sales_data[
        ["year", "month", "month_name", "quarter", "year_month"]
    ].head()
)

# =====================================
# 12. FINAL DATASET VALIDATION
# =====================================

print("\nFinal Dataset Validation")

print("Dataset Shape:", sales_data.shape)

missing_values = sales_data.isnull().sum().sum()

duplicate_records = sales_data.duplicated().sum()

print("\nTotal Missing Values:")
print(missing_values)

print("\nTotal Duplicate Records:")
print(duplicate_records)

print("\nColumn Names:")
print(sales_data.columns.tolist())

# =====================================
# 13. FINAL DATA QUALITY CHECK
# =====================================

if sales_data.empty:

    raise ValueError("Final dataset is empty!")

if missing_values > 0:

    raise ValueError("Missing values found in final dataset!")

if duplicate_records > 0:

    raise ValueError("Duplicate records found in final dataset!")

if len(sales_data) != len(order_items):

    raise ValueError("Record count mismatch after merging!")

if len(sales_data.columns) != 37:

    raise ValueError("Unexpected number of columns!")

print("\nAll Data Quality Checks Passed Successfully!")

# =====================================
# 14. EXPORT FINAL SALES DATASET
# =====================================

sales_data.to_csv(
    PROCESSED_DIR / "final_sales_dataset.csv",
    index=False
)

print("\nFinal Sales Dataset Exported Successfully!")

# =====================================
# 15. ETL PIPELINE COMPLETED
# =====================================

print("\n================================")
print("RETAIL SALES ETL PIPELINE COMPLETED!")
print("================================")