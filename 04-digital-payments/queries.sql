WITH m AS (SELECT month, SUM(transactions) tx FROM payments GROUP BY month) SELECT *, (tx-LAG(tx) OVER(ORDER BY month))*100.0/LAG(tx) OVER(ORDER BY month) mom_growth_pct FROM m;
SELECT app, SUM(transactions) tx, AVG(success_rate) success FROM payments GROUP BY app ORDER BY tx DESC;
