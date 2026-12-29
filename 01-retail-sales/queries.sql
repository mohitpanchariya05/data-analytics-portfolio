-- Revenue by category
SELECT category, SUM(revenue) revenue, SUM(profit) profit FROM retail GROUP BY category ORDER BY revenue DESC;
-- Monthly trend with window
WITH m AS (SELECT DATE_TRUNC('month',date) month, SUM(revenue) revenue FROM retail GROUP BY 1) SELECT *, LAG(revenue) OVER(ORDER BY month) prev_month FROM m;
-- Top products rank
SELECT product, SUM(revenue) revenue, RANK() OVER(ORDER BY SUM(revenue) DESC) rnk FROM retail GROUP BY product;
