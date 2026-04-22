CREATE OR REPLACE VIEW PORTFOLIO_DB.MART.V_CUSTOMER_VALUE AS
SELECT
  c.customer_id,
  c.customer_name,
  c.region,
  c.segment,
  COUNT(o.order_id) AS order_count,
  SUM(o.amount) AS lifetime_value
FROM PORTFOLIO_DB.CURATED.CUSTOMERS c
LEFT JOIN PORTFOLIO_DB.CURATED.ORDERS o
  ON c.customer_id = o.customer_id
GROUP BY 1,2,3,4;

CREATE OR REPLACE VIEW PORTFOLIO_DB.MART.MART_EXECUTIVE_KPIS AS
SELECT
  CURRENT_DATE() AS snapshot_date,
  COUNT(DISTINCT c.customer_id) AS active_customers,
  SUM(o.amount) AS total_revenue,
  AVG(o.amount) AS avg_order_value
FROM PORTFOLIO_DB.CURATED.CUSTOMERS c
LEFT JOIN PORTFOLIO_DB.CURATED.ORDERS o
  ON c.customer_id = o.customer_id;
