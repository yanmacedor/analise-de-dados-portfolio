-- Funil marketing -> CRM por canal (estrutura tipo Salesforce: Lead -> MQL -> SQL -> Opportunity)
SELECT canal,
       COUNT(*) AS leads,
       SUM(mql) AS mql,
       SUM(sql) AS sql_qualificados,
       SUM(oportunidade) AS oportunidades,
       SUM(ganho) AS ganhos,
       ROUND(100.0 * SUM(mql) / COUNT(*), 1) AS pct_mql,
       ROUND(NULLIF(SUM(custo_lead), 0) / NULLIF(SUM(ganho), 0), 0) AS cac,
       ROUND(SUM(valor_ganho) / NULLIF(SUM(custo_lead), 0), 1) AS roas
FROM leads
GROUP BY canal
ORDER BY ganhos DESC;
