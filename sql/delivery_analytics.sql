-- 1. City-Level Delivery SLA Delay Rate & Revenue Impact
SELECT
  c.city,
  COUNT(f.order_id) AS total_orders,
  SUM(CASE WHEN f.is_delayed = TRUE THEN 1 ELSE 0 END) AS delayed_orders,
  ROUND(AVG(CASE WHEN f.is_delayed = TRUE THEN 1.0 ELSE 0.0 END) * 100, 1) AS delay_rate_pct,
  ROUND(AVG(f.delay_days), 2) AS avg_delay_days,
  SUM(f.total_amount) AS total_revenue
FROM `mydelearning.ecommerce_dw.fact_orders` AS f
JOIN `mydelearning.ecommerce_dw.dim_customers` AS c
  ON f.customer_id = c.customer_id
GROUP BY c.city
ORDER BY delay_rate_pct DESC;

-- 2. Product Category Delay & Revenue Breakdown
SELECT
  p.category,
  p.product_name,
  COUNT(f.order_id) AS total_orders,
  SUM(CASE WHEN f.is_delayed = TRUE THEN 1 ELSE 0 END) AS delayed_orders,
  SUM(f.total_amount) AS total_revenue
FROM `mydelearning.ecommerce_dw.fact_orders` AS f
JOIN `mydelearning.ecommerce_dw.dim_products` AS p
  ON f.product_id = p.product_id
GROUP BY p.category, p.product_name
ORDER BY delayed_orders DESC;
