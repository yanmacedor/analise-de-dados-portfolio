-- Quem sai nos primeiros 90 dias, e onde?
-- Base: dados/admissoes.csv (sintética, ver python/gerar_base.py).
-- Corte em 30/09/2026: toda admissão (jul/2025–jun/2026) já teve a janela
-- completa de 90 dias, então ninguém entra na conta sem ter tido a chance
-- de sair — esse é o erro clássico de coorte recente em turnover.

WITH base AS (
    SELECT
        *,
        CASE
            WHEN data_desligamento IS NOT NULL
             AND data_desligamento <> ''
             AND julianday(data_desligamento) - julianday(data_admissao) <= 90
            THEN 1 ELSE 0
        END AS saiu_ate_90
    FROM admissoes
)

-- Visão geral
SELECT
    COUNT(*)                                   AS admissoes,
    SUM(saiu_ate_90)                           AS saidas_ate_90,
    ROUND(100.0 * SUM(saiu_ate_90) / COUNT(*), 1) AS pct_saida_90
FROM base;

-- Por área e turno (turno só varia em Operações e Atendimento)
WITH base AS (
    SELECT
        *,
        CASE
            WHEN data_desligamento IS NOT NULL
             AND data_desligamento <> ''
             AND julianday(data_desligamento) - julianday(data_admissao) <= 90
            THEN 1 ELSE 0
        END AS saiu_ate_90
    FROM admissoes
)
SELECT
    area,
    turno,
    COUNT(*)                                       AS admissoes,
    SUM(saiu_ate_90)                               AS saidas_ate_90,
    ROUND(100.0 * SUM(saiu_ate_90) / COUNT(*), 1)  AS pct_saida_90
FROM base
GROUP BY area, turno
ORDER BY pct_saida_90 DESC;

-- Por canal de contratação: indicação segura mais que site de vagas?
WITH base AS (
    SELECT
        *,
        CASE
            WHEN data_desligamento IS NOT NULL
             AND data_desligamento <> ''
             AND julianday(data_desligamento) - julianday(data_admissao) <= 90
            THEN 1 ELSE 0
        END AS saiu_ate_90
    FROM admissoes
)
SELECT
    canal_contratacao,
    COUNT(*)                                       AS admissoes,
    SUM(saiu_ate_90)                               AS saidas_ate_90,
    ROUND(100.0 * SUM(saiu_ate_90) / COUNT(*), 1)  AS pct_saida_90
FROM base
GROUP BY canal_contratacao
ORDER BY pct_saida_90 DESC;
