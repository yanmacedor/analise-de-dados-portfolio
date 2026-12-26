-- Estrutura alvo para a série mensal aberta do BCB (Pix x boleto)
-- fato_pagamentos(mes, meio, natureza, transacoes, valor)
SELECT mes, meio,
       SUM(transacoes) AS transacoes,
       SUM(valor) AS valor,
       ROUND(SUM(valor)/NULLIF(SUM(transacoes),0),2) AS ticket_medio
FROM fato_pagamentos
GROUP BY mes, meio
ORDER BY mes, meio;
