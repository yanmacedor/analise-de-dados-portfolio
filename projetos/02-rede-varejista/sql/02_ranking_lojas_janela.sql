-- Ranking de lojas com funcao de janela: faturamento, posicao na regiao
-- e distancia para a mediana. A regiao sozinha engana (numero de lojas difere).
WITH por_loja AS (
    SELECT loja, regiao, SUM(valor_total) AS faturamento, COUNT(*) AS vendas
    FROM vendas_rede
    GROUP BY loja, regiao
)
SELECT loja, regiao, faturamento,
       RANK() OVER (ORDER BY faturamento DESC) AS posicao_geral,
       RANK() OVER (PARTITION BY regiao ORDER BY faturamento DESC) AS posicao_regiao,
       ROUND(faturamento / AVG(faturamento) OVER (), 2) AS vs_media
FROM por_loja
ORDER BY posicao_geral;
