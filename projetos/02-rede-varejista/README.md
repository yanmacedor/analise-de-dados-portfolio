# Rede varejista: quais lojas puxam o resultado?


![Dashboard: desempenho das 30 lojas da rede varejista, ranking e regiões](imagens/dashboard.png)


Dados sintéticos, criados para estudo. Imaginei uma rede com 30 lojas em cinco regiões, vendendo cinco categorias, de julho a dezembro de 2026. São 5.000 vendas, R$ 1.164.122,69 de faturamento e ticket médio de R$ 232,82.

## O que eu olhei

- **Região:** Nordeste responde por 37,7% do faturamento e Norte por 25,7%. Antes de comemorar, um cuidado: isso reflete também quantas lojas caíram em cada região na base sintética. Comparação justa pede faturamento por loja, não só o total.
- **Categoria:** bem equilibrada, entre 19,5% e 20,7% cada. Nenhuma categoria sustenta a rede sozinha.
- **Loja:** a melhor (Loja 08, R$ 47.894,26) fatura cerca de 52% a mais que a última (Loja 14, R$ 31.405,09). Essa distância, com o mesmo mix de categorias, é onde eu investigaria primeiro: ponto, equipe, ruptura de estoque ou só tamanho da loja?

As consultas estão em `sql/`. A base fica em `dados/vendas_rede.csv`.

## Análise: o que vi, o que aprendi e como eu atacaria o problema

O que vi: o resultado da rede não depende de uma categoria, depende de loja. Quando o mix é parecido e o faturamento por loja varia tanto, o problema costuma estar na operação local, não no sortimento.

O que aprendi fazendo: total por região engana. Sem normalizar por número de lojas e por dias abertos, qualquer ranking vira torcida. Também aprendi a desconfiar de média sem olhar a distribuição: o ticket médio esconde loja boa e loja ruim no mesmo número.

Como eu solucionaria: primeiro, um painel simples por loja com faturamento por dia aberto, ticket, conversão e ruptura, atualizado toda semana. Depois, comparar lojas parecidas (mesma região e porte) e visitar as que ficam abaixo da mediana por três semanas seguidas. A meta não é punir loja, é achar a causa: falta de produto, escala errada no pico ou preço fora da praça. Se a sua empresa tem esse tipo de variação entre unidades e quer enxergar onde está o vazamento, me chama no LinkedIn que eu mostro como monto esse acompanhamento.
