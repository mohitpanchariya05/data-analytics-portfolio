SELECT category, AVG(cpi_index) avg_cpi FROM cpi GROUP BY category;
WITH m AS (SELECT month, AVG(cpi_index) cpi FROM cpi GROUP BY month) SELECT *, (cpi-LAG(cpi,12) OVER(ORDER BY month))*100.0/LAG(cpi,12) OVER(ORDER BY month) yoy_inflation_pct FROM m;
