# Dicionário e método

`vendas_rede.csv`: 5.000 linhas, jul-dez/2026 (dez parcial), sintético. Colunas: data, loja (30), regiao (5), categoria (5), quantidade, valor_total. Comparação regional normalizada por loja, pois o total reflete quantas lojas cada região tem.

## DAX (Power BI)
```dax
Faturamento = SUM(vendas_rede[valor_total])
Receita por Loja = DIVIDE([Faturamento], DISTINCTCOUNT(vendas_rede[loja]))
Mediana Loja = MEDIANX(VALUES(vendas_rede[loja]), [Faturamento])
```
Modelo: fato vendas, dimensões loja/região/categoria/calendário.

## Limitações
Receita não ajustada por porte, dias abertos ou fluxo; dezembro parcial não comparável; base sintética.
