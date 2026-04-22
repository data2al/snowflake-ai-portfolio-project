-- Replace the model name and prompt patterns to match your account's enabled Cortex features.

CREATE OR REPLACE VIEW PORTFOLIO_DB.MART.V_AI_PROMPT_INPUT AS
SELECT OBJECT_CONSTRUCT(
  'snapshot_date', snapshot_date,
  'active_customers', active_customers,
  'total_revenue', total_revenue,
  'avg_order_value', avg_order_value
) AS payload
FROM PORTFOLIO_DB.MART.MART_EXECUTIVE_KPIS;

SELECT SNOWFLAKE.CORTEX.COMPLETE(
  'llama3.1-70b',
  'Summarize portfolio performance for an executive audience using this JSON payload: ' || payload::STRING
) AS executive_summary
FROM PORTFOLIO_DB.MART.V_AI_PROMPT_INPUT;
