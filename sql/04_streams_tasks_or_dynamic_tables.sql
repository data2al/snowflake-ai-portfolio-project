CREATE OR REPLACE STREAM PORTFOLIO_DB.RAW.CUSTOMERS_STREAM
  ON TABLE PORTFOLIO_DB.RAW.CUSTOMERS_RAW;

CREATE OR REPLACE STREAM PORTFOLIO_DB.RAW.ORDERS_STREAM
  ON TABLE PORTFOLIO_DB.RAW.ORDERS_RAW;

CREATE OR REPLACE TASK PORTFOLIO_DB.CURATED.LOAD_CUSTOMERS_TASK
  WAREHOUSE = PORTFOLIO_WH
  SCHEDULE = 'USING CRON 0 * * * * America/New_York'
AS
MERGE INTO PORTFOLIO_DB.CURATED.CUSTOMERS tgt
USING (
  SELECT customer_id, customer_name, email, region, segment, signup_date
  FROM PORTFOLIO_DB.RAW.CUSTOMERS_STREAM
) src
ON tgt.customer_id = src.customer_id
WHEN MATCHED THEN UPDATE SET
  customer_name = src.customer_name,
  email = src.email,
  region = src.region,
  segment = src.segment,
  signup_date = src.signup_date
WHEN NOT MATCHED THEN INSERT (
  customer_id, customer_name, email, region, segment, signup_date
) VALUES (
  src.customer_id, src.customer_name, src.email, src.region, src.segment, src.signup_date
);

CREATE OR REPLACE DYNAMIC TABLE PORTFOLIO_DB.MART.MONTHLY_REVENUE
  TARGET_LAG = '15 MINUTE'
  WAREHOUSE = PORTFOLIO_WH
AS
SELECT
  DATE_TRUNC('MONTH', order_date) AS revenue_month,
  SUM(amount) AS revenue
FROM PORTFOLIO_DB.CURATED.ORDERS
GROUP BY 1;
