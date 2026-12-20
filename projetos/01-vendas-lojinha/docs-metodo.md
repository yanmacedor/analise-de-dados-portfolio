# Dicionário e método

`vendas.csv`: 600 linhas, set-nov/2026, sintético. Colunas: data, canal (loja/instagram/whatsapp/site), produto, quantidade, preco_unitario, desconto_pct (0/5/10/15), valor_total = quantidade*preco*(1-desconto). Validação: conferência linha a linha sem divergência (python/analise_desconto.py).

## DAX (Power BI)
```dax
Faturamento = SUM(vendas[valor_total])
Ticket Medio = DIVIDE([Faturamento], COUNTROWS(vendas))
Pedidos com Desconto % = DIVIDE(CALCULATE(COUNTROWS(vendas), vendas[desconto_pct]>0), COUNTROWS(vendas))
```
Modelo: fato vendas, dimensões canal/produto/calendário em estrela.

## Limitações
Associação desconto-ticket não prova causalidade; sem custo, margem não é calculável; base sintética não representa loja real.
