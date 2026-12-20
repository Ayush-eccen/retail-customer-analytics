-- SQLite-compatible analysis. Each named report is exported by analyze.py.
-- report: category_performance
SELECT category, COUNT(*) AS customers, SUM(purchase_amount) AS revenue_usd,
ROUND(100.0 * SUM(purchase_amount) / (SELECT SUM(purchase_amount) FROM customer), 2) AS revenue_share_pct,
ROUND(AVG(purchase_amount),2) AS average_purchase
FROM customer GROUP BY category ORDER BY revenue_usd DESC;
-- report: loyalty_subscription
SELECT loyalty_segment, COUNT(*) AS customers,
ROUND(100.0 * AVG(CASE WHEN subscription_status='Yes' THEN 1.0 ELSE 0.0 END),2) AS subscriber_pct,
ROUND(AVG(purchase_amount),2) AS avg_purchase_usd
FROM customer GROUP BY loyalty_segment ORDER BY customers DESC;
-- report: discount_comparison
SELECT category, discount_applied, COUNT(*) AS customers,
ROUND(AVG(purchase_amount),2) AS avg_purchase_usd,
ROUND(AVG(review_rating),2) AS avg_rating
FROM customer GROUP BY category, discount_applied ORDER BY category, discount_applied;
-- report: seasonal_category
SELECT season, category, COUNT(*) AS customers, SUM(purchase_amount) AS revenue_usd
FROM customer GROUP BY season, category ORDER BY season, revenue_usd DESC;
-- report: product_rank
WITH totals AS (
 SELECT category, item_purchased, COUNT(*) AS customers, SUM(purchase_amount) AS revenue_usd
 FROM customer GROUP BY category,item_purchased
), ranked AS (
 SELECT *, DENSE_RANK() OVER(PARTITION BY category ORDER BY revenue_usd DESC) AS revenue_rank FROM totals
)
SELECT * FROM ranked WHERE revenue_rank <= 3 ORDER BY category,revenue_rank,item_purchased;
-- report: age_segments
SELECT age_group, COUNT(*) AS customers, SUM(purchase_amount) AS revenue_usd,
ROUND(AVG(purchase_amount),2) AS avg_purchase_usd
FROM customer GROUP BY age_group ORDER BY revenue_usd DESC;
-- report: subscriptions
SELECT subscription_status, COUNT(*) AS customers, SUM(purchase_amount) AS revenue_usd,
ROUND(AVG(purchase_amount),2) AS avg_purchase_usd FROM customer GROUP BY subscription_status;
