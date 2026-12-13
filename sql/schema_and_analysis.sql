-- Nassau Candy Distributor profitability project
-- MySQL 8+. Import the cleaned CSV into a table named candy_orders.
-- Column names below assume spaces have been replaced with underscores.

CREATE TABLE IF NOT EXISTS candy_orders (
    row_id BIGINT,
    order_id VARCHAR(100),
    order_date DATE,
    ship_date DATE,
    ship_mode VARCHAR(100),
    customer_id VARCHAR(100),
    country_region VARCHAR(150),
    city VARCHAR(150),
    state_province VARCHAR(150),
    postal_code VARCHAR(30),
    division VARCHAR(100),
    region VARCHAR(100),
    product_id VARCHAR(100),
    product_name VARCHAR(255),
    sales DECIMAL(14,2),
    units DECIMAL(14,2),
    gross_profit DECIMAL(14,2),
    cost DECIMAL(14,2)
);

-- 1. Overall KPIs (weighted gross margin)
SELECT SUM(sales) AS revenue,
       SUM(gross_profit) AS gross_profit,
       SUM(cost) AS total_cost,
       SUM(gross_profit) / NULLIF(SUM(sales), 0) * 100 AS gross_margin_pct
FROM candy_orders
WHERE sales > 0 AND sales IS NOT NULL
  AND gross_profit IS NOT NULL AND cost IS NOT NULL;

-- 2. Product profitability leaderboard
SELECT product_id, product_name,
       SUM(sales) AS revenue,
       SUM(gross_profit) AS gross_profit,
       SUM(cost) AS total_cost,
       SUM(units) AS units,
       SUM(gross_profit) / NULLIF(SUM(sales), 0) * 100 AS gross_margin_pct,
       SUM(gross_profit) / NULLIF(SUM(units), 0) AS profit_per_unit
FROM candy_orders
WHERE sales > 0 AND gross_profit IS NOT NULL AND cost IS NOT NULL
GROUP BY product_id, product_name
ORDER BY gross_profit DESC;

-- 3. Division performance
SELECT division, SUM(sales) AS revenue, SUM(gross_profit) AS gross_profit,
       SUM(gross_profit) / NULLIF(SUM(sales), 0) * 100 AS gross_margin_pct
FROM candy_orders
WHERE sales > 0 AND gross_profit IS NOT NULL
GROUP BY division
ORDER BY gross_profit DESC;

-- 4. Products with sales but weak margin (threshold can be changed)
SELECT product_id, product_name, SUM(sales) AS revenue,
       SUM(gross_profit) AS gross_profit,
       SUM(gross_profit) / NULLIF(SUM(sales), 0) * 100 AS gross_margin_pct
FROM candy_orders
WHERE sales > 0 AND gross_profit IS NOT NULL
GROUP BY product_id, product_name
HAVING SUM(gross_profit) / NULLIF(SUM(sales), 0) * 100 < 20
ORDER BY revenue DESC;

-- 5. Monthly trend
SELECT DATE_FORMAT(order_date, '%Y-%m') AS order_month,
       SUM(sales) AS revenue, SUM(gross_profit) AS gross_profit,
       SUM(gross_profit) / NULLIF(SUM(sales), 0) * 100 AS gross_margin_pct
FROM candy_orders
WHERE order_date IS NOT NULL AND sales > 0
GROUP BY DATE_FORMAT(order_date, '%Y-%m')
ORDER BY order_month;

-- 6. Pareto / cumulative contribution by product
WITH product_totals AS (
    SELECT product_id, product_name, SUM(sales) AS revenue, SUM(gross_profit) AS profit
    FROM candy_orders
    WHERE sales > 0 AND gross_profit IS NOT NULL
    GROUP BY product_id, product_name
),
ranked AS (
    SELECT *,
      SUM(revenue) OVER (ORDER BY revenue DESC ROWS UNBOUNDED PRECEDING) /
        NULLIF(SUM(revenue) OVER (), 0) * 100 AS cumulative_revenue_pct,
      SUM(profit) OVER (ORDER BY profit DESC ROWS UNBOUNDED PRECEDING) /
        NULLIF(SUM(profit) OVER (), 0) * 100 AS cumulative_profit_pct
    FROM product_totals
)
SELECT * FROM ranked ORDER BY revenue DESC;

-- 7. Regional concentration
SELECT region, state_province, SUM(sales) AS revenue, SUM(gross_profit) AS profit
FROM candy_orders
WHERE sales > 0 AND gross_profit IS NOT NULL
GROUP BY region, state_province
ORDER BY revenue DESC;

-- 8. Data-quality review
SELECT
  COUNT(*) AS total_rows,
  SUM(sales IS NULL) AS missing_sales,
  SUM(gross_profit IS NULL) AS missing_profit,
  SUM(cost IS NULL) AS missing_cost,
  SUM(sales <= 0) AS non_positive_sales,
  SUM(units IS NULL OR units <= 0) AS missing_or_nonpositive_units
FROM candy_orders;
