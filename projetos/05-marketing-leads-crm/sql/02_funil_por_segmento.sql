-- Mesmo funil, recorte por segmento: onde o lead qualifica melhor?
SELECT segmento, COUNT(*) AS leads, SUM(mql) AS mql,
       ROUND(100.0*SUM(mql)/COUNT(*),1) AS pct_mql,
       SUM(ganho) AS ganhos,
       ROUND(SUM(custo_lead)/NULLIF(SUM(ganho),0),0) AS cac
FROM leads GROUP BY segmento ORDER BY pct_mql DESC;
