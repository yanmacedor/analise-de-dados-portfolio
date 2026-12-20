-- Ranking de lojas com participacao no faturamento da rede
SELECT
    loja,
    regiao,
    COUNT(*)              AS vendas,
    SUM(valor)            AS faturamento,
    ROUND(AVG(valor), 2)  AS ticket_medio,
    RANK() OVER (ORDER BY SUM(valor) DESC) AS posicao
FROM vendas_rede
GROUP BY loja, regiao
ORDER BY faturamento DESC;
