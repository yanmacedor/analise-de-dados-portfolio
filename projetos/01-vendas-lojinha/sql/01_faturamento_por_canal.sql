-- Faturamento, pedidos e ticket medio por canal de venda
SELECT
    canal,
    COUNT(*)                         AS pedidos,
    SUM(valor_total)                 AS faturamento,
    ROUND(AVG(valor_total), 2)       AS ticket_medio,
    ROUND(100.0 * SUM(valor_total) / SUM(SUM(valor_total)) OVER (), 1) AS pct_faturamento
FROM vendas
GROUP BY canal
ORDER BY faturamento DESC;
