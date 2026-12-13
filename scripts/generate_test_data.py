# RETAIL SALES ANALYTICS - TEST DATA GENERATION

import pandas as pd
from pathlib import Path

# =====================================
# 1. PROJECT DIRECTORIES
# =====================================

BASE_DIR = Path(__file__).resolve().parent.parent

RAW_DIR = BASE_DIR / "data" / "raw"
TEST_DIR = BASE_DIR / "data" / "test_upload"

TEST_DIR.mkdir(parents=True, exist_ok=True)

# =====================================
# 2. LOAD EXISTING DATASETS
# =====================================

customers = pd.read_csv(RAW_DIR / "customers.csv")
products = pd.read_csv(RAW_DIR / "products.csv")
orders = pd.read_csv(RAW_DIR / "orders.csv")
order_items = pd.read_csv(RAW_DIR / "order_items.csv")

print("Existing datasets loaded successfully!")

# =====================================
# 3. FIND MAXIMUM IDS
# =====================================

max_customer_id = int(customers["customer_id"].max())
max_product_id = int(products["product_id"].max())
max_order_id = int(orders["order_id"].max())
max_item_id = int(order_items["order_item_id"].max())

# =====================================
# 4. GENERATE NEW CUSTOMERS
# =====================================

new_customers = customers.head(10).copy()

new_customers["customer_id"] = range(
    max_customer_id + 1,
    max_customer_id + 11
)

new_customers["customer_name"] = [
    f"Test Customer {i}" for i in range(1, 11)
]

new_customers["email"] = [
    f"testcustomer{i}@example.com"
    for i in new_customers["customer_id"]
]

# =====================================
# 5. GENERATE NEW PRODUCTS
# =====================================

new_products = products.head(10).copy()

new_products["product_id"] = range(
    max_product_id + 1,
    max_product_id + 11
)

new_products["product_name"] = [
    f"Test Product {i}" for i in range(1, 11)
]

# =====================================
# 6. GENERATE NEW ORDERS
# =====================================

new_orders = orders.head(10).copy()

new_orders["order_id"] = range(
    max_order_id + 1,
    max_order_id + 11
)

new_orders["customer_id"] = (
    new_customers["customer_id"].to_numpy()
)

new_orders["order_date"] = (
    pd.Timestamp.today().strftime("%Y-%m-%d")
)

new_orders["order_status"] = "Delivered"

new_orders["shipping_city"] = (
    new_customers["city"].to_numpy()
)

new_orders["shipping_state"] = (
    new_customers["state"].to_numpy()
)

# =====================================
# 7. GENERATE NEW ORDER ITEMS
# =====================================

new_items = order_items.head(10).copy()

new_items["order_item_id"] = range(
    max_item_id + 1,
    max_item_id + 11
)

new_items["order_id"] = (
    new_orders["order_id"].to_numpy()
)

new_items["product_id"] = (
    new_products["product_id"].to_numpy()
)

new_items["quantity"] = 2

new_items["unit_price"] = (
    new_products["list_price"].to_numpy()
)

new_items["unit_cost"] = (
    new_products["unit_cost"].to_numpy()
)

new_items["discount_pct"] = 10

# =====================================
# 8. CALCULATE SALES AND PROFIT
# =====================================

new_items["gross_amount"] = (
    new_items["quantity"] *
    new_items["unit_price"]
).round(2)

new_items["discount_amount"] = (
    new_items["gross_amount"] *
    new_items["discount_pct"] / 100
).round(2)

new_items["net_sales"] = (
    new_items["gross_amount"] -
    new_items["discount_amount"]
).round(2)

new_items["total_cost"] = (
    new_items["quantity"] *
    new_items["unit_cost"]
).round(2)

new_items["profit"] = (
    new_items["net_sales"] -
    new_items["total_cost"]
).round(2)

# =====================================
# 9. EXPORT TEST DATASETS
# =====================================

new_customers.to_csv(
    TEST_DIR / "customers.csv", index=False
)

new_products.to_csv(
    TEST_DIR / "products.csv", index=False
)

new_orders.to_csv(
    TEST_DIR / "orders.csv", index=False
)

new_items.to_csv(
    TEST_DIR / "order_items.csv", index=False
)

# =====================================
# 10. FINAL SUMMARY
# =====================================

print("\n================================")
print("TEST DATA GENERATED SUCCESSFULLY!")
print("================================")

print("New Customers:", len(new_customers))
print("New Products:", len(new_products))
print("New Orders:", len(new_orders))
print("New Order Items:", len(new_items))

print("\nTest Files Location:", TEST_DIR)

print("\nExpected Total Sales Records:",
      len(order_items) + len(new_items))

print("================================")