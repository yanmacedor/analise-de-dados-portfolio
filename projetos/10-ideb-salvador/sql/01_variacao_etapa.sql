SELECT etapa, MAX(CASE WHEN ano=2025 THEN ideb END) - MAX(CASE WHEN ano=2023 THEN ideb END) AS variacao
FROM ideb_salvador GROUP BY etapa ORDER BY variacao DESC;
