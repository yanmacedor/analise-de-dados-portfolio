-- Resumo da triagem sobre dados/triagem_resultado.csv
-- (gerado por python/triagem.py a partir da base sintética rotulada).
-- A pergunta: quanto a fila automática acerta, e quanto sobra para humano?

SELECT
    revisao_humana,
    COUNT(*)                                   AS casos,
    ROUND(100.0 * COUNT(*) / SUM(COUNT(*)) OVER (), 1) AS pct_casos,
    ROUND(100.0 * AVG(acertou = 'sim'), 1)     AS acuracia_pct
FROM triagem_resultado
GROUP BY revisao_humana;

-- A margem entre a 1ª e a 2ª categoria separa acerto de erro?
SELECT
    margem,
    COUNT(*)                               AS casos,
    ROUND(100.0 * AVG(acertou = 'sim'), 1) AS acuracia_pct
FROM triagem_resultado
GROUP BY margem
ORDER BY margem;

-- Onde a regra mais confunde (esperada x prevista, só erros)
SELECT
    categoria_esperada,
    categoria_prevista,
    COUNT(*) AS erros
FROM triagem_resultado
WHERE acertou = 'nao'
GROUP BY categoria_esperada, categoria_prevista
ORDER BY erros DESC, categoria_esperada
LIMIT 5;
