-- Customer Behavior & Retention Analysis | PostgreSQL
-- Run after importing Customer_Transactions.csv into customer_transactions.

-- 1. Overall business KPIs
SELECT
    COUNT(*) AS total_customers,
    SUM(churned) AS churned_customers,
    ROUND(100.0 * AVG(churned), 2) AS churn_rate_pct,
    ROUND(AVG(annual_income), 2) AS avg_annual_income,
    ROUND(AVG(spending_score), 2) AS avg_spending_score,
    ROUND(AVG(num_purchases), 2) AS avg_purchase_count,
    ROUND(AVG(avg_purchase_value), 2) AS avg_purchase_value
FROM customer_transactions;

-- 2. Estimated customer value (proxy, not audited revenue)
SELECT
    SUM(num_purchases * avg_purchase_value) AS estimated_customer_value_total,
    AVG(num_purchases * avg_purchase_value) AS avg_estimated_customer_value
FROM customer_transactions;

-- 3. Churn by spending segment
WITH segmented AS (
    SELECT *,
        CASE
            WHEN spending_score <= 25 THEN 'Low'
            WHEN spending_score <= 50 THEN 'Below Average'
            WHEN spending_score <= 75 THEN 'Above Average'
            ELSE 'High'
        END AS spending_segment
    FROM customer_transactions
)
SELECT spending_segment,
       COUNT(*) AS customers,
       ROUND(100.0 * AVG(churned), 2) AS churn_rate_pct,
       ROUND(AVG(num_purchases), 2) AS avg_purchases
FROM segmented
GROUP BY spending_segment
ORDER BY MIN(spending_score);

-- 4. Engagement and churn
SELECT
    CASE
        WHEN website_visits_per_month <= 5 THEN 'Low'
        WHEN website_visits_per_month <= 15 THEN 'Moderate'
        WHEN website_visits_per_month <= 25 THEN 'High'
        ELSE 'Very High'
    END AS engagement_segment,
    COUNT(*) AS customers,
    ROUND(100.0 * AVG(churned), 2) AS churn_rate_pct,
    ROUND(AVG(cart_abandon_rate) * 100, 2) AS avg_cart_abandon_pct
FROM customer_transactions
GROUP BY 1
ORDER BY 1;

-- 5. Country performance
SELECT country,
       COUNT(*) AS customers,
       ROUND(100.0 * AVG(churned), 2) AS churn_rate_pct,
       ROUND(SUM(num_purchases * avg_purchase_value), 2) AS estimated_customer_value
FROM customer_transactions
GROUP BY country
ORDER BY estimated_customer_value DESC;

-- 6. Membership tenure and retention
SELECT membership_years,
       COUNT(*) AS customers,
       ROUND(100.0 * AVG(churned), 2) AS churn_rate_pct
FROM customer_transactions
GROUP BY membership_years
ORDER BY membership_years;

-- 7. Feedback themes: exact feedback strings ranked by frequency
SELECT feedback_text,
       COUNT(*) AS feedback_count,
       ROUND(100.0 * COUNT(*) / SUM(COUNT(*)) OVER (), 2) AS share_pct
FROM customer_transactions
GROUP BY feedback_text
ORDER BY feedback_count DESC;

-- 8. Potential at-risk customers for a retention review.
-- Rule-based screening only; not a predictive churn model.
SELECT customer_id, country, spending_score, website_visits_per_month,
       cart_abandon_rate, membership_years, last_purchase_date
FROM customer_transactions
WHERE churned = 0
  AND spending_score <= 25
  AND website_visits_per_month <= 10
  AND cart_abandon_rate >= 0.60
ORDER BY cart_abandon_rate DESC, last_purchase_date ASC;

-- 9. Recency from the latest date observed in the dataset.
WITH snapshot AS (SELECT MAX(last_purchase_date) AS snapshot_date FROM customer_transactions)
SELECT c.customer_id, c.last_purchase_date,
       (s.snapshot_date - c.last_purchase_date) AS recency_days
FROM customer_transactions c
CROSS JOIN snapshot s
ORDER BY recency_days DESC;
