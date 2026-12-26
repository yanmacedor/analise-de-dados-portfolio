# Método e medidas — marketing/leads/CRM

Modelo estrela: fato_leads (1 linha por lead) ligada a dim_canal, dim_mes e dim_segmento.

Medidas DAX documentadas:
- Leads = COUNTROWS(fato_leads)
- MQL = SUM(fato_leads[mql]); Taxa MQL % = DIVIDE([MQL],[Leads])
- Ganhos = SUM(fato_leads[ganho]); CAC = DIVIDE([Investimento],[Ganhos])
- ROAS = DIVIDE([Receita Ganha],[Investimento])
- CPL = DIVIDE([Investimento],[Leads])

Decisão técnica: CAC usa só custo de mídia por lead; custo de ferramenta/equipe fica fora e está declarado no README. Orgânico tem CAC nulo, não zero, para não puxar média.
