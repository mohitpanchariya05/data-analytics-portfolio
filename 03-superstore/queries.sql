SELECT segment, SUM(sales) sales, SUM(profit) profit FROM superstore GROUP BY segment;
SELECT discount, AVG(profit) avg_profit FROM superstore GROUP BY discount ORDER BY discount;
