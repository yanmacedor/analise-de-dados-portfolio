SELECT regiao, COUNT(*) AS entregas,
       ROUND(100.0*SUM(no_prazo)/COUNT(*),1) AS pct_no_prazo
FROM entregas GROUP BY regiao ORDER BY pct_no_prazo;
