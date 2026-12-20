-- Espera media e faltas por turno (quem faltou nao entra na espera)
SELECT
    turno,
    COUNT(*)                                            AS agendamentos,
    ROUND(100.0 * AVG(faltou), 1)                       AS pct_faltas,
    ROUND(AVG(CASE WHEN faltou = 0 THEN espera_min END), 1) AS espera_media_min
FROM atendimentos
GROUP BY turno
ORDER BY espera_media_min;
