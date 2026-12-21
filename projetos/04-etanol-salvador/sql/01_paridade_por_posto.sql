-- Paridade etanol/gasolina no mesmo posto e coleta (Salvador/BA)
-- Limiar nao e fixo: 0,70 e a regra classica; pela energia, hoje perto de 0,73.
WITH precos AS (
    SELECT cnpj, bairro, bandeira, data_coleta,
           MAX(CASE WHEN produto = 'ETANOL'   THEN valor_venda END) AS etanol,
           MAX(CASE WHEN produto = 'GASOLINA' THEN valor_venda END) AS gasolina
    FROM anp_precos
    WHERE estado = 'BA' AND municipio = 'SALVADOR'
    GROUP BY cnpj, bairro, bandeira, data_coleta
)
SELECT bairro, bandeira, etanol, gasolina,
       ROUND(etanol / gasolina, 3) AS paridade,
       CASE WHEN etanol / gasolina < 0.70 THEN 'etanol (regra 70%)'
            WHEN etanol / gasolina < 0.73 THEN 'etanol (limiar energia)'
            ELSE 'gasolina' END AS compensa
FROM precos
WHERE etanol IS NOT NULL AND gasolina IS NOT NULL
ORDER BY paridade;
