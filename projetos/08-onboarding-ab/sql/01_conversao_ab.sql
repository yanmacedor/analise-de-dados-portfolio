SELECT grupo, COUNT(*) AS usuarios, SUM(ativou) AS ativados,
       ROUND(100.0*SUM(ativou)/COUNT(*),1) AS pct_ativacao
FROM ab GROUP BY grupo;
