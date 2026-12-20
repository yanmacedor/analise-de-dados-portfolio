-- Quais produtos sustentam a loja?
-- Pedidos, unidades, faturamento e participacao no total.
-- Uso SUM() OVER () para a participacao sem precisar de subconsulta.
SELECT
    produto,
    COUNT(*)                AS pedidos,
    SUM(quantidade)         AS unidades,
    ROUND(SUM(valor_total), 2) AS faturamento,
    ROUND(AVG(valor_total), 2) AS ticket_medio,
    ROUND(100.0 * SUM(valor_total) / SUM(SUM(valor_total)) OVER (), 1) AS pct_faturamento
FROM vendas
GROUP BY produto
ORDER BY faturamento DESC;
