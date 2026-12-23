# Etanol compensa em Salvador?

Toda vez que paro no posto fico na mesma dúvida, então fui olhar o dado em vez de chutar pela regra dos 70%.

Fonte: ANP, série histórica de preços de combustíveis (microdados por posto), arquivo das quatro últimas semanas baixado em 21/12/2026. Filtro: Salvador/BA. Amostra da ANP, não censo: 204 coletas entre 23/11 e 16/12/2026 (76 gasolina, 76 aditivada, 52 etanol).

## Primeira olhada

- Etanol: média R$ 4,70/L, mediana R$ 4,73, de R$ 4,21 a R$ 5,09.
- Gasolina comum: média R$ 6,37/L, mediana R$ 6,29, de R$ 5,99 a R$ 6,99.
- Paridade média: 73,8%. Pela regra clássica dos 70%, gasolina compensa na média da cidade.

O ponto que me interessa não é a média, é a dispersão: etanol de R$ 4,21 a R$ 5,09 na mesma cidade e janela. Em posto barato o etanol pode compensar mesmo com a média contra. É isso que vou destrinchar: paridade por posto e bairro, bandeira branca vs. bandeira, e consistência do posto barato semana a semana.

Sobre o limiar: 70% é média empírica de frota. Pela energia dos combustíveis, com a mistura atual o limiar fica perto de 73%, e varia por modelo de carro. Vou tratar o limiar como parâmetro (68/70/73/75%), não como verdade fixa.

## Como reproduzir

`python/baixar_anp.py` baixa o arquivo oficial e filtra Salvador. Próximos passos: série mensal 2026 inteira, normalização de bairro, modelo estrela e medidas DAX de paridade e custo por 1.000 km.

## Paridade por posto muda a conversa

Cruzando etanol e gasolina no mesmo posto, só 13 postos da amostra tinham os dois preços na janela. Paridade mediana de 76,9%: só 1 posto abaixo de 70% e 3 abaixo de 73%. Ou seja, mesmo caçando posto, etanol compensando é exceção nesta janela, não regra.

Bairro ajuda mais: etanol médio de R$ 4,45 na Costa Azul e R$ 4,57 em Brotas/Nazaré, contra média da cidade de R$ 4,70. E bandeira branca aparece com gasolina média de R$ 6,18, abaixo de Vibra (R$ 6,41) e Ipiranga (R$ 6,49), mas a amostra é pequena e bairro confunde, então não fecho conclusão ainda.

## O que ainda falta para fechar

A janela de quatro semanas é curta. O próximo passo é a série mensal de 2026 da ANP para ver se a paridade de 73,8% é o normal do ano ou um momento, e normalizar os nomes de bairro antes de comparar regiões da cidade. Também quero custo por 1.000 km nos limiares de 68%, 70%, 73% e 75%, porque a regra dos 70% sozinha esconde o consumo real de cada carro.
