SELECT transportadora, COUNT(*) AS entregas,
       ROUND(100.0*SUM(no_prazo)/COUNT(*),1) AS pct_no_prazo,
       ROUND(AVG(dias),2) AS dias_medios, AVG(custo_frete) AS frete
FROM entregas GROUP BY transportadora ORDER BY pct_no_prazo DESC;
