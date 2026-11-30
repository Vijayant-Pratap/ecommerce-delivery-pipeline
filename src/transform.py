import pandas as pd
from extract import extract_daily_orders

def transform_to_star_schema(raw_df: pd.DataFrame) -> dict:
    """Cleans raw orders, calculates SLA delivery delays, and splits into Star Schema tables."""
    df = raw_df.copy()

    # 1. Deduplicate incoming orders just in case the source sent duplicates
    df = df.drop_duplicates(subset=["order_id"])

    # 2. Convert text dates into real calendar dates to calculate delivery delay
    promised = pd.to_datetime(df["promised_date"])
    actual = pd.to_datetime(df["actual_delivery_date"])

    # Positive number = days late; 0 or negative = delivered on time or early
    df["delay_days"] = (actual - promised).dt.days
    df["is_delayed"] = df["delay_days"] > 0
    df["total_amount"] = df["quantity"] * df["unit_price"]

    # 3. Build Dimension Tables (unique lookup profiles)
    dim_customers = df[["customer_id", "customer_name", "city"]].drop_duplicates().reset_index(drop=True)
    dim_products = df[["product_id", "product_name", "category", "unit_price"]].drop_duplicates().reset_index(drop=True)

    # 4. Build Central Fact Table (IDs, Foreign Keys & numeric metrics only)
    fact_orders = df[[
        "order_id",
        "order_date",
        "promised_date",
        "actual_delivery_date",
        "customer_id",
        "product_id",
        "quantity",
        "total_amount",
        "delay_days",
        "is_delayed"
    ]].copy()

    print(f"Transformed into Star Schema: {len(dim_customers)} customers, {len(dim_products)} products, {len(fact_orders)} orders.")
    return {
        "dim_customers": dim_customers,
        "dim_products": dim_products,
        "fact_orders": fact_orders
    }

if __name__ == "__main__":
    raw = extract_daily_orders(15)
    tables = transform_to_star_schema(raw)
    print("\n--- SAMPLE FACT_ORDERS TABLE ---")
    print(tables["fact_orders"][["order_id", "customer_id", "total_amount", "delay_days", "is_delayed"]].head(8))

