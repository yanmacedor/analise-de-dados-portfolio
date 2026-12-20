-- O desconto esta ajudando?
-- Comparo pedidos com e sem desconto: se o desconto funcionasse
-- para vender mais por pedido, a quantidade media deveria subir
-- junto com o desconto. Aqui ela fica praticamente parada.
SELECT
    desconto_pct,
    COUNT(*)                   AS pedidos,
    SUM(quantidade)            AS unidades,
    ROUND(AVG(quantidade), 2)  AS unidades_por_pedido,
    ROUND(SUM(valor_total), 2) AS faturamento,
    ROUND(AVG(valor_total), 2) AS ticket_medio
FROM vendas
GROUP BY desconto_pct
ORDER BY desconto_pct;

-- Quanto foi concedido em desconto, por canal?
-- valor concedido = preco cheio - valor pago
SELECT
    canal,
    COUNT(*) AS pedidos,
    ROUND(100.0 * SUM(CASE WHEN desconto_pct > 0 THEN 1 ELSE 0 END) / COUNT(*), 1) AS pct_pedidos_com_desconto,
    ROUND(AVG(desconto_pct), 1) AS desconto_medio_pct,
    ROUND(SUM(preco_unitario * quantidade * desconto_pct / 100.0), 2) AS valor_concedido
FROM vendas
GROUP BY canal
ORDER BY valor_concedido DESC;
