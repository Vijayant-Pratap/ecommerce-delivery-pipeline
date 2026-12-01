# E-Commerce & Delivery Delay Analytics Pipeline

An end-to-end Data Engineering pipeline that extracts daily e-commerce orders, engineers delivery SLA delay metrics, models data into a **Star Schema**, orchestrates workflows with **Prefect**, packages the runtime in **Docker**, and loads tables into **Google BigQuery** for logistics analytics.

## Architecture
`Extract (Python)` ➔ `Transform & Star Schema Modeling (Pandas)` ➔ `Orchestrate (Prefect)` ➔ `Containerize (Docker)` ➔ `Warehouse & Analytics (Google BigQuery)`

## Star Schema Data Model
* **`fact_orders`:** Order IDs, order/promised/actual delivery dates, Foreign Keys (`customer_id`, `product_id`), `total_amount`, `delay_days`, and `is_delayed`.
* **`dim_customers`:** Deduplicated customer profiles (`customer_id`, `customer_name`, `city`).
* **`dim_products`:** Deduplicated product catalog (`product_id`, `product_name`, `category`, `unit_price`).

## Quickstart (Run with Docker)
```bash
docker build --network=host -t ecommerce-pipeline .
docker run ecommerce-pipeline
```

