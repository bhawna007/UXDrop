
-- UXDROP: BUSINESS ANALYSIS QUERIES

-- 1. Overall business KPIs
SELECT
    COUNT(*) AS total_sessions,
    SUM(purchases) AS total_purchases,
    ROUND(AVG(purchase_conversion) * 100, 2)
        AS purchase_conversion_rate
FROM sessions;


-- 2. Device-wise performance
SELECT
    device_type,
    COUNT(*) AS total_sessions,
    SUM(purchase_conversion) AS purchasing_sessions,
    ROUND(AVG(purchase_conversion) * 100, 2)
        AS conversion_rate
FROM sessions
GROUP BY device_type
ORDER BY conversion_rate DESC;


-- 3. Traffic source performance
SELECT
    traffic_source,
    COUNT(*) AS total_sessions,
    SUM(purchase_conversion) AS purchasing_sessions,
    ROUND(AVG(purchase_conversion) * 100, 2)
        AS conversion_rate
FROM sessions
GROUP BY traffic_source
ORDER BY conversion_rate DESC;


-- 4. Funnel stage analysis
SELECT
    SUM(product_viewed) AS product_view_sessions,
    SUM(cart_conversion) AS cart_sessions,
    SUM(checkout_conversion) AS checkout_sessions,
    SUM(purchase_conversion) AS purchase_sessions
FROM sessions;


-- 5. Engagement-wise conversion
SELECT
    engagement_category,
    COUNT(*) AS total_sessions,
    SUM(purchase_conversion) AS purchases,
    ROUND(AVG(purchase_conversion) * 100, 2)
        AS conversion_rate
FROM sessions
GROUP BY engagement_category
ORDER BY conversion_rate DESC;


-- 6. Checkout abandonment sessions
SELECT
    COUNT(*) AS checkout_without_purchase
FROM sessions
WHERE checkout_without_purchase = 1;


-- 7. Sessions with high page views
SELECT
    COUNT(*) AS high_page_view_sessions,
    SUM(purchase_conversion) AS purchases
FROM sessions
WHERE high_page_views = 1;
