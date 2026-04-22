CREATE OR REPLACE TABLE PORTFOLIO_DB.RAW.CUSTOMERS_RAW (
  customer_id STRING,
  customer_name STRING,
  email STRING,
  region STRING,
  segment STRING,
  signup_date DATE
);

CREATE OR REPLACE TABLE PORTFOLIO_DB.RAW.ORDERS_RAW (
  order_id STRING,
  customer_id STRING,
  order_date DATE,
  amount NUMBER(12,2),
  status STRING
);

CREATE OR REPLACE TABLE PORTFOLIO_DB.CURATED.CUSTOMERS (
  customer_id STRING,
  customer_name STRING,
  email STRING,
  region STRING,
  segment STRING,
  signup_date DATE,
  created_at TIMESTAMP_NTZ DEFAULT CURRENT_TIMESTAMP()
);

CREATE OR REPLACE TABLE PORTFOLIO_DB.CURATED.ORDERS (
  order_id STRING,
  customer_id STRING,
  order_date DATE,
  amount NUMBER(12,2),
  status STRING,
  created_at TIMESTAMP_NTZ DEFAULT CURRENT_TIMESTAMP()
);
