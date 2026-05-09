-- ============================================================
-- RETAIL SALES PERFORMANCE — SQL ANALYSIS
-- Portfolio Project | Business / Data / BI Analyst
-- Dataset: Sample Superstore (9,994 orders)
-- ============================================================

-- ============================================================
-- Q1: Overall KPIs
-- ============================================================
SELECT
    COUNT(*)                                            AS total_orders,
    ROUND(SUM(Sales), 2)                               AS total_sales,
    ROUND(SUM(Profit), 2)                              AS total_profit,
    ROUND(SUM(Profit) / SUM(Sales) * 100, 2)          AS profit_margin_pct,
    SUM(CASE WHEN Profit < 0 THEN 1 ELSE 0 END)        AS loss_orders,
    ROUND(SUM(CASE WHEN Profit < 0 THEN 1.0 ELSE 0 END)
          / COUNT(*) * 100, 1)                          AS loss_order_pct
FROM orders;


-- ============================================================
-- Q2: Sales & Profit by Category
-- ============================================================
SELECT
    Category,
    COUNT(*)                                            AS total_orders,
    ROUND(SUM(Sales), 2)                               AS total_sales,
    ROUND(SUM(Profit), 2)                              AS total_profit,
    ROUND(SUM(Profit) / SUM(Sales) * 100, 2)          AS profit_margin_pct,
    ROUND(SUM(Profit) * 100.0
          / SUM(SUM(Profit)) OVER (), 1)               AS pct_of_total_profit
FROM orders
GROUP BY Category
ORDER BY total_profit DESC;


-- ============================================================
-- Q3: Profit by Region
-- ============================================================
SELECT
    Region,
    COUNT(*)                                            AS total_orders,
    ROUND(SUM(Sales), 2)                               AS total_sales,
    ROUND(SUM(Profit), 2)                              AS total_profit,
    ROUND(SUM(Profit) / SUM(Sales) * 100, 2)          AS profit_margin_pct,
    SUM(CASE WHEN Profit < 0 THEN 1 ELSE 0 END)        AS loss_orders
FROM orders
GROUP BY Region
ORDER BY total_profit DESC;


-- ============================================================
-- Q4: Sub-Category Performance (ranked)
-- ============================================================
SELECT
    Category,
    [Sub-Category],
    ROUND(SUM(Sales), 2)                               AS total_sales,
    ROUND(SUM(Profit), 2)                              AS total_profit,
    ROUND(SUM(Profit) / SUM(Sales) * 100, 2)          AS profit_margin_pct,
    COUNT(*)                                            AS total_orders
FROM orders
GROUP BY Category, [Sub-Category]
ORDER BY total_profit DESC;


-- ============================================================
-- Q5: Discount Impact on Profitability
-- Business context: Does discounting hurt profit?
-- ============================================================
SELECT
    CASE
        WHEN Discount = 0          THEN '0% - No Discount'
        WHEN Discount <= 0.10      THEN '1-10%'
        WHEN Discount <= 0.20      THEN '11-20%'
        WHEN Discount <= 0.30      THEN '21-30%'
        WHEN Discount <= 0.50      THEN '31-50%'
        ELSE '51%+'
    END                                                AS discount_range,
    COUNT(*)                                            AS total_orders,
    ROUND(AVG(Sales), 2)                               AS avg_sales,
    ROUND(AVG(Profit), 2)                              AS avg_profit,
    ROUND(AVG(Profit / Sales * 100), 2)               AS avg_margin_pct,
    SUM(CASE WHEN Profit < 0 THEN 1 ELSE 0 END)        AS loss_orders
FROM orders
GROUP BY discount_range
ORDER BY
    CASE discount_range
        WHEN '0% - No Discount' THEN 1
        WHEN '1-10%'            THEN 2
        WHEN '11-20%'           THEN 3
        WHEN '21-30%'           THEN 4
        WHEN '31-50%'           THEN 5
        ELSE 6
    END;


-- ============================================================
-- Q6: Customer Segment Analysis
-- ============================================================
SELECT
    Segment,
    COUNT(*)                                            AS total_orders,
    ROUND(SUM(Sales), 2)                               AS total_sales,
    ROUND(SUM(Profit), 2)                              AS total_profit,
    ROUND(AVG(Sales), 2)                               AS avg_order_value,
    ROUND(SUM(Profit) / SUM(Sales) * 100, 2)          AS profit_margin_pct
FROM orders
GROUP BY Segment
ORDER BY total_profit DESC;


-- ============================================================
-- Q7: Top 10 Most Profitable States
-- ============================================================
SELECT
    State,
    Region,
    COUNT(*)                                            AS total_orders,
    ROUND(SUM(Sales), 2)                               AS total_sales,
    ROUND(SUM(Profit), 2)                              AS total_profit,
    ROUND(SUM(Profit) / SUM(Sales) * 100, 2)          AS profit_margin_pct
FROM orders
GROUP BY State, Region
ORDER BY total_profit DESC
LIMIT 10;


-- ============================================================
-- Q8: Bottom 10 States (Losing Money)
-- ============================================================
SELECT
    State,
    Region,
    COUNT(*)                                            AS total_orders,
    ROUND(SUM(Sales), 2)                               AS total_sales,
    ROUND(SUM(Profit), 2)                              AS total_profit
FROM orders
GROUP BY State, Region
ORDER BY total_profit ASC
LIMIT 10;


-- ============================================================
-- Q9: Ship Mode Analysis
-- Business context: Does faster shipping cost more profit?
-- ============================================================
SELECT
    [Ship Mode],
    COUNT(*)                                            AS total_orders,
    ROUND(SUM(Sales), 2)                               AS total_sales,
    ROUND(SUM(Profit), 2)                              AS total_profit,
    ROUND(SUM(Profit) / SUM(Sales) * 100, 2)          AS profit_margin_pct,
    ROUND(AVG(Discount), 3)                            AS avg_discount
FROM orders
GROUP BY [Ship Mode]
ORDER BY total_profit DESC;


-- ============================================================
-- Q10: Category × Region Cross Analysis
-- Business context: Which combo is most/least profitable?
-- ============================================================
SELECT
    Category,
    Region,
    ROUND(SUM(Sales), 2)                               AS total_sales,
    ROUND(SUM(Profit), 2)                              AS total_profit,
    ROUND(SUM(Profit) / SUM(Sales) * 100, 2)          AS profit_margin_pct,
    COUNT(*)                                            AS total_orders
FROM orders
GROUP BY Category, Region
ORDER BY Category, total_profit DESC;
