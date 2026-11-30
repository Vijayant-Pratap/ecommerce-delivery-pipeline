import random
from datetime import datetime, timedelta
import pandas as pd

def extract_daily_orders(num_orders: int = 50) -> pd.DataFrame:
    """Simulates extracting raw daily e-commerce orders from an API/database."""
    customers = [
        {"customer_id": "C001", "customer_name": "Rahul Verma", "city": "Kanpur"},
        {"customer_id": "C002", "customer_name": "Ananya Singh", "city": "Lucknow"},
        {"customer_id": "C003", "customer_name": "Vikram Patel", "city": "Mumbai"},
        {"customer_id": "C004", "customer_name": "Priya Nair", "city": "Bengaluru"},
        {"customer_id": "C005", "customer_name": "Rohan Sharma", "city": "Delhi"},
    ]

    products = [
        {"product_id": "P101", "product_name": "Wireless Earbuds", "category": "Electronics", "unit_price": 1999},
        {"product_id": "P102", "product_name": "Running Shoes", "category": "Footwear", "unit_price": 2499},
        {"product_id": "P103", "product_name": "Stainless Water Bottle", "category": "Home", "unit_price": 599},
        {"product_id": "P104", "product_name": "Mechanical Keyboard", "category": "Electronics", "unit_price": 3499},
    ]

    raw_records = []
    base_date = datetime(2026, 11, 30)

    for i in range(1, num_orders + 1):
        cust = random.choice(customers)
        prod = random.choice(products)
        qty = random.randint(1, 3)

        # Order placed 1 to 7 days ago
        order_date = base_date - timedelta(days=random.randint(1, 7))
        # Promised delivery is always 3 days after order_date
        promised_date = order_date + timedelta(days=3)
        # Actual delivery takes between 2 days (early) and 6 days (delayed!)
        actual_delivery_days = random.choice([2, 3, 3, 4, 5, 6])
        actual_date = order_date + timedelta(days=actual_delivery_days)

        raw_records.append({
            "order_id": f"ORD-{1000 + i}",
            "order_date": order_date.strftime("%Y-%m-%d"),
            "promised_date": promised_date.strftime("%Y-%m-%d"),
            "actual_delivery_date": actual_date.strftime("%Y-%m-%d"),
            "customer_id": cust["customer_id"],
            "customer_name": cust["customer_name"],
            "city": cust["city"],
            "product_id": prod["product_id"],
            "product_name": prod["product_name"],
            "category": prod["category"],
            "unit_price": prod["unit_price"],
            "quantity": qty,
        })

    df = pd.DataFrame(raw_records)
    print(f"Extracted {len(df)} raw e-commerce orders.")
    return df

if __name__ == "__main__":
    sample_df = extract_daily_orders(10)
    print(sample_df[["order_id", "city", "product_name", "promised_date", "actual_delivery_date"]])
