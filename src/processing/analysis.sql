-- 1. Sales summary by category
SELECT
    category,
    COUNT(*)                        AS total_orders,
    SUM(quantity)                   AS units_sold,
    ROUND(SUM(total)::NUMERIC, 2)   AS revenue
FROM clean_sales
WHERE category IS NOT NULL
GROUP BY category
ORDER BY revenue DESC;

-- 2. Monthly revenue trend
SELECT
    TO_CHAR(order_date, 'YYYY-MM')  AS month,
    COUNT(*)                        AS orders,
    ROUND(SUM(total)::NUMERIC, 2)   AS revenue
FROM clean_sales
WHERE order_date IS NOT NULL
GROUP BY month
ORDER BY month;

-- 3. Top 10 customers by revenue
SELECT
    customer,
    COUNT(*)                        AS orders,
    ROUND(SUM(total)::NUMERIC, 2)   AS revenue
FROM clean_sales
WHERE customer IS NOT NULL
GROUP BY customer
ORDER BY revenue DESC
LIMIT 10;

-- 4. Revenue by region and status
SELECT
    region,
    status,
    COUNT(*)                        AS orders,
    ROUND(SUM(total)::NUMERIC, 2)   AS revenue
FROM clean_sales
WHERE region IS NOT NULL AND status IS NOT NULL
GROUP BY region, status
ORDER BY region, status;

-- 5. Data quality report: NULLs per column
SELECT
    COUNT(*) FILTER (WHERE customer   IS NULL) AS missing_customer,
    COUNT(*) FILTER (WHERE email      IS NULL) AS missing_email,
    COUNT(*) FILTER (WHERE quantity   IS NULL) AS missing_quantity,
    COUNT(*) FILTER (WHERE unit_price IS NULL) AS missing_price,
    COUNT(*) FILTER (WHERE total      IS NULL) AS missing_total,
    COUNT(*) FILTER (WHERE order_date IS NULL) AS missing_date,
    COUNT(*) FILTER (WHERE region     IS NULL) AS missing_region,
    COUNT(*) FILTER (WHERE status     IS NULL) AS missing_status
FROM clean_sales;
