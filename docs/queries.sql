-- QUESTÃO 3
SELECT COUNT(*) AS q3_cnt
FROM prod.fct_monthly_zone_revenue;

-- QUESTÃO 4
SELECT
  pickup_zone,
  SUM(revenue_monthly_total_amount) AS total_rev_2020
FROM prod.fct_monthly_zone_revenue
WHERE service_type = 'Green'
  AND revenue_month >= DATE '2020-01-01'
  AND revenue_month <  DATE '2021-01-01'
GROUP BY 1
ORDER BY 2 DESC
LIMIT 1;

-- QUESTÃO 5
SELECT
  SUM(total_monthly_trips) AS trips_oct_2019
FROM prod.fct_monthly_zone_revenue
WHERE service_type = 'Green'
  AND revenue_month = DATE '2019-10-01';

-- QUESTÃO 6
SELECT COUNT(*) AS q6_cnt
FROM prod.stg_fhv_tripdata;
