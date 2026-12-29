SELECT employment, COUNT(*) customers, AVG(defaulted)*100 default_rate FROM loans GROUP BY employment;
SELECT CASE WHEN credit_score<550 THEN 'Poor' WHEN credit_score<700 THEN 'Fair' ELSE 'Good' END band, AVG(defaulted)*100 default_rate FROM loans GROUP BY band;
