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

## Fechando a conta por 1.000 km

Paridade em percentual não paga boleto, então traduzi para custo por distância em `python/custo_por_1000km.py`, usando as médias já publicadas aqui (etanol R$ 4,70/L, gasolina R$ 6,37/L) e uma premissa ilustrativa de 11 km/L na gasolina. O consumo no etanol entra como razão desse valor, porque é aí que os carros diferem:

| Razão etanol/gasolina | Equilíbrio do etanol | Custo do etanol/1.000 km | Contra a gasolina (R$ 579,09) |
|---|---|---|---|
| 68% | R$ 4,33/L | R$ 628,34 | +R$ 49,25 |
| 70% | R$ 4,46/L | R$ 610,39 | +R$ 31,30 |
| 73% | R$ 4,65/L | R$ 585,31 | +R$ 6,21 |
| 75% | R$ 4,78/L | R$ 569,70 | -R$ 9,39 |

O que isso muda na leitura: na média da cidade, o etanol só compensa para um carro bem eficiente no etanol (razão de 75%). Mas o preço de equilíbrio mostra onde caçar: abaixo de R$ 4,46/L o etanol já empata na regra clássica dos 70%, e a média da Costa Azul na amostra foi R$ 4,45/L (paridade de 69,9% contra a gasolina média). O posto mais barato, a R$ 4,21/L, fica em 66,1% de paridade e compensa em qualquer um dos cenários. A decisão, então, não é "etanol ou gasolina em Salvador", é "neste posto, com o consumo do meu carro".

Limite que continua valendo: quatro semanas de amostra da ANP não são o ano. Para dizer se a paridade de 73,8% é o normal de Salvador eu precisaria da série mensal de 2026 inteira e de normalizar os nomes de bairro antes de comparar regiões. Também não medi consumo de carro nenhum aqui: os 11 km/L e as razões são cenários, e o preço de equilíbrio é a parte que não depende dessa premissa.

Se você trabalha com preço, varejo ou dado público e quer trocar ideia sobre como transformar uma regra de bolso em conta conferível, me chama no LinkedIn.
