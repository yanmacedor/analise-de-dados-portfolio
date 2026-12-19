# Vendas de uma lojinha: de onde vem o faturamento?

Projeto de estudo com dados sintéticos, gerados por mim para praticar análise sem expor dado de cliente nenhum. A ideia é simples: uma loja pequena que vende na loja física, no Instagram, no WhatsApp e pelo site. Quero responder três perguntas:

1. Qual canal traz mais faturamento?
2. O desconto está ajudando ou só comendo a margem?
3. Quais produtos sustentam a loja?

## Dados

`dados/vendas.csv` — 600 vendas entre setembro e novembro de 2026, com produto, canal, quantidade, preço, desconto e valor total. Faturamento do período: R$ 106.304,16. Ticket médio: R$ 177,17.

## O que já fiz

- [x] Geração e conferência da base
- [ ] Consultas SQL por canal e produto
- [ ] Análise em Python com gráficos
- [ ] Dashboard (Power BI) documentado com as medidas DAX
- [ ] Conclusões

## Como reproduzir

As consultas ficam em `sql/` e rodam em qualquer banco que aceite SQL padrão (testei a lógica em SQLite). O notebook de análise vai em `notebooks/`.
