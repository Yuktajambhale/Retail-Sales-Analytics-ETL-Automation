# =====================================
# RETAIL SALES - MANUAL ORDER ENTRY
# =====================================

import pandas as pd
from pathlib import Path
from datetime import datetime
from tempfile import TemporaryDirectory
from decimal import Decimal, ROUND_HALF_UP

from scripts.process_upload import process_upload


# =====================================
# 1. SET PROJECT DIRECTORIES
# =====================================

BASE_DIR = Path(__file__).resolve().parent.parent
RAW_DIR = BASE_DIR / "data" / "raw"


# =====================================
# 2. ROUND FINANCIAL VALUES
# =====================================

def money(value):

    return value.quantize(
        Decimal("0.01"),
        rounding=ROUND_HALF_UP
    )


# =====================================
# 3. CREATE MANUAL ORDER
# =====================================

def create_manual_order(order_data):

    print("Manual Order Processing Started!")

    # Read form values

    customer_id = int(order_data["customer_id"])
    product_id = int(order_data["product_id"])
    quantity = int(order_data["quantity"])

    unit_price = Decimal(str(order_data["unit_price"]))
    discount_pct = Decimal(str(order_data["discount_pct"]))

    payment_method = order_data["payment_method"]

    order_date = datetime.strptime(
        order_data["order_date"],
        "%Y-%m-%d"
    ).strftime("%Y-%m-%d")


    # =====================================
    # 4. VALIDATE INPUT VALUES
    # =====================================

    if customer_id <= 0 or product_id <= 0:
        raise ValueError("Invalid Customer or Product ID!")

    if quantity <= 0:
        raise ValueError("Quantity must be greater than zero!")

    if not unit_price.is_finite() or unit_price <= 0:
        raise ValueError("Invalid unit price!")

    if not discount_pct.is_finite() or not 0 <= discount_pct <= 100:
        raise ValueError("Discount must be between 0 and 100!")

    valid_payments = [
        "UPI",
        "Credit Card",
        "Debit Card",
        "Cash on Delivery",
        "Net Banking",
        "Wallet"
    ]

    if payment_method not in valid_payments:
        raise ValueError("Invalid payment method!")


    # =====================================
    # 5. LOAD EXISTING DATASETS
    # =====================================

    customers = pd.read_csv(
        RAW_DIR / "customers.csv"
    )

    products = pd.read_csv(
        RAW_DIR / "products.csv"
    )

    orders = pd.read_csv(
        RAW_DIR / "orders.csv",
        usecols=["order_id"]
    )

    order_items = pd.read_csv(
        RAW_DIR / "order_items.csv",
        usecols=["order_item_id"]
    )


    # =====================================
    # 6. VALIDATE CUSTOMER AND PRODUCT
    # =====================================

    customer = customers[
        customers["customer_id"] == customer_id
    ]

    product = products[
        products["product_id"] == product_id
    ]

    if customer.empty:
        raise ValueError("Customer ID does not exist!")

    if product.empty:
        raise ValueError("Product ID does not exist!")

    customer = customer.iloc[0]
    product = product.iloc[0]

    print("Customer and Product Validated!")


    # =====================================
    # 7. GENERATE NEW IDS
    # =====================================

    order_id = int(orders["order_id"].max()) + 1

    order_item_id = int(
        order_items["order_item_id"].max()
    ) + 1


    # =====================================
    # 8. CALCULATE FINANCIAL VALUES
    # =====================================

    unit_cost = Decimal(str(product["unit_cost"]))

    gross_amount = money(quantity * unit_price)

    discount_amount = money(
        gross_amount * discount_pct / 100
    )

    net_sales = money(
        gross_amount - discount_amount
    )

    total_cost = money(quantity * unit_cost)

    profit = money(net_sales - total_cost)


    # =====================================
    # 9. CREATE NEW ORDER
    # =====================================

    new_order = pd.DataFrame([{

        "order_id": order_id,
        "customer_id": customer_id,
        "order_date": order_date,
        "order_status": "Delivered",
        "payment_method": payment_method,
        "sales_channel": "Website",
        "shipping_city": customer["city"],
        "shipping_state": customer["state"]

    }])


    # =====================================
    # 10. CREATE NEW ORDER ITEM
    # =====================================

    new_order_item = pd.DataFrame([{

        "order_item_id": order_item_id,
        "order_id": order_id,
        "product_id": product_id,
        "quantity": quantity,
        "unit_price": float(unit_price),
        "discount_pct": float(discount_pct),
        "gross_amount": float(gross_amount),
        "discount_amount": float(discount_amount),
        "net_sales": float(net_sales),
        "unit_cost": float(unit_cost),
        "total_cost": float(total_cost),
        "profit": float(profit)

    }])


    # =====================================
    # 11. CREATE TEMPORARY CSV FILES
    # =====================================

    with TemporaryDirectory() as temp_dir:

        temp_path = Path(temp_dir)

        orders_file = temp_path / "orders.csv"

        items_file = temp_path / "order_items.csv"

        new_order.to_csv(
            orders_file,
            index=False
        )

        new_order_item.to_csv(
            items_file,
            index=False
        )


        # =====================================
        # 12. RUN EXISTING AUTOMATION
        # =====================================

        result = process_upload({

            "orders": orders_file,
            "order_items": items_file

        })


    # =====================================
    # 13. RETURN ORDER DETAILS
    # =====================================

    result["order_id"] = order_id
    result["order_item_id"] = order_item_id
    result["net_sales"] = float(net_sales)
    result["profit"] = float(profit)

    print("Manual Order Added Successfully!")

    return result


# =====================================
# 14. MODULE READY
# =====================================

if __name__ == "__main__":

    print("================================")
    print("MANUAL ORDER MODULE READY!")
    print("================================")