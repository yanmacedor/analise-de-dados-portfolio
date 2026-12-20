# Vendas de uma lojinha: de onde vem o faturamento?


![Dashboard do projeto](imagens/dashboard.png)

Projeto de estudo com dados sintéticos, gerados por mim para praticar análise sem expor dado de cliente nenhum. A ideia é simples: uma loja pequena que vende na loja física, no Instagram, no WhatsApp e pelo site. Quero responder três perguntas:

1. Qual canal traz mais faturamento?
2. O desconto está ajudando ou só comendo a margem?
3. Quais produtos sustentam a loja?

## Dados

`dados/vendas.csv` — 600 vendas entre setembro e novembro de 2026, com produto, canal, quantidade, preço, desconto e valor total. Faturamento do período: R$ 106.304,16. Ticket médio: R$ 177,17.

## O que já fiz

- [x] Geração e conferência da base
- [x] Consultas SQL por canal e produto
- [x] Consulta SQL de desconto (ajuda ou só come margem?)
- [ ] Análise em Python com gráficos
- [ ] Dashboard (Power BI) documentado com as medidas DAX
- [ ] Conclusões

## Como reproduzir

As consultas ficam em `sql/` e rodam em qualquer banco que aceite SQL padrão (testei a lógica em SQLite). O notebook de análise vai em `notebooks/`.

## O que as consultas mostraram até aqui

Rodei as três consultas em `sql/` sobre a base sintética (600 vendas, set–nov/2026) e conferi os números direto do CSV:

**Canal** (`01_faturamento_por_canal.sql`): o WhatsApp lidera com R$ 30.937,64 (162 pedidos, ticket de R$ 190,97), seguido do site com R$ 30.025,75 (174 pedidos). Instagram (R$ 23.593,50) e loja física (R$ 21.747,27) vêm atrás. Ou seja: o canal que mais fatura não é o que tem mais pedidos — o ticket do WhatsApp segura a liderança.

**Produto** (`02_faturamento_por_produto.sql`): quatro produtos sustentam a loja — tênis casual (R$ 26.586,72; 25,0% do faturamento), mochila (R$ 23.257,11; 21,9%), calça jeans (R$ 22.479,36; 21,1%) e vestido floral (R$ 21.552,15; 20,3%). Juntos, 88,3% do total. Camiseta básica e boné vendem unidade (139 e 157), mas com ticket baixo (R$ 73,73 e R$ 62,42) ficam em 6,2% e 5,5%.

**Desconto** (`03_desconto.sql`): aqui foi a parte que me chamou atenção. Em 330 dos 600 pedidos houve desconto (5%, 10% ou 15%), somando R$ 5.828,85 concedidos sobre um preço cheio de R$ 112.132,90. Só que a quantidade por pedido quase não muda: 1,61 unidade sem desconto, 1,68 com 5%, 1,60 com 10% e 1,58 com 15%. E o ticket cai conforme o desconto sobe (R$ 190,47 sem desconto; R$ 146,91 com 15%). Nesta base, o desconto não está fazendo o cliente levar mais itens — está só reduzindo o valor do pedido. Vale o cuidado: isso é associação, não prova de causa; pode ser que o desconto seja aplicado justamente nos produtos de ticket menor. É o que quero separar na análise em Python.

Por canal, quem mais concede desconto em valor é o site (R$ 1.747,07), mas quem mais usa desconto em proporção de pedidos é a loja física (62,5% dos pedidos, desconto médio de 5,7%).

Próximo passo: repetir essa leitura em Python (pandas), cruzando desconto com produto para ver se o efeito some ou se confirma, e gerar os gráficos.
