# Marketing, leads e CRM: qual canal traz cliente, não só lead?

Vaga de dados em marketing/CRM pede sempre a mesma coisa: juntar plataforma de anúncio (Meta, Google, LinkedIn) com o funil do CRM (tipo Salesforce: Lead -> MQL -> SQL -> Opportunity -> Closed Won) e responder onde o dinheiro volta. Montei esse exemplar com base sintética rotulada: 1.800 leads de set a nov/2026, gerados pelo `python/gerar_leads.py` com seed fixa. Nenhum dado real de empresa.

## O funil por canal

| Canal | Leads | % MQL | SQL | Oportunidades | Ganhos | CAC | ROAS |
|---|---|---|---|---|---|---|---|
| Google Ads | 582 | 41,4% | 144 | 90 | 23 | R$ 1.619 | 6,3x |
| LinkedIn Ads | 271 | 64,6% | 102 | 52 | 20 | R$ 1.599 | 5,8x |
| Meta Ads | 755 | 24,9% | 128 | 68 | 16 | R$ 1.793 | 5,8x |
| Orgânico | 192 | 49,0% | 52 | 39 | 13 | - | - |

A consulta está em `sql/01_funil_por_canal.sql`.

## O que eu vi

Meta Ads traz o maior volume (755 leads) e o lead mais barato, mas só 24,9% viram MQL, e o CAC fecha o maior dos três canais pagos: R$ 1.793. LinkedIn é o inverso: lead caro, pouco volume, mas 64,6% de MQL e CAC de R$ 1.599. Google fica no meio em volume e lidera em ganhos (23) e ROAS (6,3x). Orgânico, sem custo de mídia, ainda entrega 13 ganhos: é o canal que ninguém olha porque não tem fatura.

Se eu fosse o analista dessa operação, minha recomendação seria testar mover parte da verba de Meta para Google/LinkedIn e acompanhar CAC e taxa de MQL por semana, em vez de otimizar CPL, que é a métrica que faz o Meta parecer o melhor canal.

## Limitações honestas

Base sintética com regras que eu mesmo desenhei (score maior no LinkedIn, menor no Meta), então o resultado mostra o método, não o mercado. Numa operação real eu ligaria UTM + ID do lead no CRM, trataria deduplicação e janela de atribuição, e separaria custo de mídia de custo de ferramenta/equipe no CAC.

Trabalha com marketing ou CRM e quer trocar ideia sobre funil e atribuição? Me chama no LinkedIn.

## E por segmento?

Recortei o mesmo funil por segmento (`sql/02_funil_por_segmento.sql`): saúde qualifica melhor (41,5% de MQL, 381 leads), varejo vem logo atrás (40,2%) mas fecha só 11 ganhos, o menor número. Ou seja, qualificar não é fechar: varejo gera MQL que não vira contrato na mesma proporção. Numa operação real eu investigaria tempo de resposta do vendedor por segmento antes de culpar a mídia.

![Dashboard do projeto 05-marketing-leads-crm](imagens/dashboard.png)
