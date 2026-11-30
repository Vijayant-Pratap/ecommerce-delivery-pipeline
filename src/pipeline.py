import os
import pandas as pd
from prefect import task, flow
from extract import extract_daily_orders
from transform import transform_to_star_schema

@task(retries=2, retry_delay_seconds=3)
def extract_task(num_orders: int = 100) -> pd.DataFrame:
    return extract_daily_orders(num_orders)

@task
def transform_task(raw_df: pd.DataFrame) -> dict:
    return transform_to_star_schema(raw_df)

@task
def load_to_csv_task(star_tables: dict, output_dir: str = "data"):
    os.makedirs(output_dir, exist_ok=True)
    for table_name, df in star_tables.items():
        file_path = os.path.join(output_dir, f"{table_name}.csv")
        df.to_csv(file_path, index=False)
        print(f"Saved {len(df)} rows -> {file_path}")

@flow(name="Ecommerce-Delivery-Analytics-Pipeline")
def run_ecommerce_pipeline(num_orders: int = 100):
    raw_orders = extract_task(num_orders)
    star_schema_tables = transform_task(raw_orders)
    load_to_csv_task(star_schema_tables)

if __name__ == "__main__":
    run_ecommerce_pipeline(100)
