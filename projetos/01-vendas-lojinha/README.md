# Vendas de uma lojinha: de onde vem o faturamento?


![Dashboard: WhatsApp lidera a receita e o desconto reduz o ticket da lojinha](imagens/dashboard.png)


Projeto de estudo com dados sintéticos, gerados por mim para praticar análise sem expor dado de cliente nenhum. A ideia é simples: uma loja pequena que vende na loja física, no Instagram, no WhatsApp e pelo site. Quero responder três perguntas:

1. Qual canal traz mais faturamento?
2. O desconto está ajudando ou só comendo a margem?
3. Quais produtos sustentam a loja?

## Dados

`dados/vendas.csv` — 600 vendas entre setembro e novembro de 2026, com produto, canal, quantidade, preço, desconto e valor total. Faturamento do período: R$ 106.304,16. Ticket médio: R$ 177,17.

## O que já fiz

- [x] Geração e conferência da base
- [x] Script gerador da base, com seed (`python/gerar_base.py`)
- [x] Consultas SQL por canal e produto
- [x] Consulta SQL de desconto (ajuda ou só come margem?)
- [x] Análise em Python: desconto cruzado com produto (`python/analise_desconto.py`)
- [x] Notebook de exploração inicial (`notebooks/01_exploracao.ipynb`)
- [x] Testes de qualidade da base (`python/testes_qualidade.py`)
- [ ] Dashboard (Power BI) documentado com as medidas DAX
- [ ] Conclusões

## Como reproduzir

As consultas ficam em `sql/` e rodam em qualquer banco que aceite SQL padrão (testei a lógica em SQLite). A análise em Python fica em `python/` e roda com pandas: `python python/analise_desconto.py`, da raiz do projeto. Para gerar uma base equivalente (mesmo esquema e regras, outra amostra), `python python/gerar_base.py` — só biblioteca padrão, seed 42 por padrão, saída em `dados/vendas_gerada.csv`. Antes de confiar em qualquer número, `python python/testes_qualidade.py` confere a base (só biblioteca padrão).

## O que as consultas mostraram até aqui

Rodei as três consultas em `sql/` sobre a base sintética (600 vendas, set–nov/2026) e conferi os números direto do CSV:

**Canal** (`01_faturamento_por_canal.sql`): o WhatsApp lidera com R$ 30.937,64 (162 pedidos, ticket de R$ 190,97), seguido do site com R$ 30.025,75 (174 pedidos). Instagram (R$ 23.593,50) e loja física (R$ 21.747,27) vêm atrás. Ou seja: o canal que mais fatura não é o que tem mais pedidos — o ticket do WhatsApp segura a liderança.

**Produto** (`02_faturamento_por_produto.sql`): quatro produtos sustentam a loja — tênis casual (R$ 26.586,72; 25,0% do faturamento), mochila (R$ 23.257,11; 21,9%), calça jeans (R$ 22.479,36; 21,1%) e vestido floral (R$ 21.552,15; 20,3%). Juntos, 88,3% do total. Camiseta básica e boné vendem unidade (139 e 157), mas com ticket baixo (R$ 73,73 e R$ 62,42) ficam em 6,2% e 5,5%.

**Desconto** (`03_desconto.sql`): aqui foi a parte que me chamou atenção. Em 330 dos 600 pedidos houve desconto (5%, 10% ou 15%), somando R$ 5.828,85 concedidos sobre um preço cheio de R$ 112.132,90. Só que a quantidade por pedido quase não muda: 1,61 unidade sem desconto, 1,68 com 5%, 1,60 com 10% e 1,58 com 15%. E o ticket cai conforme o desconto sobe (R$ 190,47 sem desconto; R$ 146,91 com 15%). Nesta base, o desconto não está fazendo o cliente levar mais itens — está só reduzindo o valor do pedido. Vale o cuidado: isso é associação, não prova de causa; pode ser que o desconto seja aplicado justamente nos produtos de ticket menor. É o que quero separar na análise em Python.

Por canal, quem mais concede desconto em valor é o site (R$ 1.747,07), mas quem mais usa desconto em proporção de pedidos é a loja física (62,5% dos pedidos, desconto médio de 5,7%).

## O desconto se confirma dentro de cada produto?

Era a dúvida que ficou do SQL: e se o desconto estivesse concentrado nos produtos baratos, e o ticket menor fosse efeito do mix? Rodei `python/analise_desconto.py` (pandas) cruzando desconto com produto. Antes, conferi a base: nos 600 pedidos, o `valor_total` bate com quantidade x preço - desconto, sem divergência.

Não é efeito de mix. O desconto está espalhado por todos os produtos (de 48,6% dos pedidos do vestido floral a 62,8% dos do boné) e, dentro do mesmo produto, o comportamento se divide:

- Nos itens mais baratos, o desconto até acompanha um pouco mais de unidade: boné vai de 1,51 para 1,76 unidade por pedido e o ticket sobe de R$ 60,42 para R$ 63,60; calça jeans vai de 1,49 para 1,65 e o ticket fica praticamente igual (R$ 193,58 sem desconto, R$ 193,95 com).
- Nos itens caros, é o contrário: tênis casual cai de 1,49 para 1,38 unidade e o ticket despenca de R$ 297,41 para R$ 248,15 (-16,6%); vestido floral, de 1,87 para 1,71 unidade e ticket de R$ 224,26 para R$ 185,14 (-17,4%); mochila, de 1,72 para 1,65 e ticket de R$ 257,44 para R$ 223,82 (-13,1%).

Ou seja: onde o desconto custa mais em reais, ele não traz unidade a mais — só reduz o valor do pedido. Mês a mês o quadro é estável (setembro a novembro, faturamento entre R$ 33.637,52 e R$ 37.089,35), então não parece um mês fora da curva puxando o resultado.

Cuidado de sempre: base sintética e associação, não experimento. Numa loja real, o próximo passo seria testar: segurar o desconto nos itens caros por algumas semanas e comparar conversão e ticket com o período anterior, em vez de decidir só pela média histórica.

## E a base, dá para reproduzir?

Pergunta que eu mesmo me fiz relendo o projeto: o `vendas.csv` estava aqui, mas o script que gerou ele, não. Sem o gerador, ninguém — nem eu daqui a três meses — sabe quais regras desenharam a base.

Escrevi então o `python/gerar_base.py`: mesmo esquema, mesmos produtos e preços fixos, canais e faixas de desconto com pesos calibrados pelas proporções da base publicada, e seed fixa (42) para a saída ser sempre a mesma. Rodei duas vezes e conferi: arquivo idêntico. Com outra seed sai outra amostra comparável.

Um cuidado deliberado: o script **não** sobrescreve o `dados/vendas.csv`. A base publicada foi gerada antes de eu versionar o gerador, e é ela que sustenta todos os números citados acima — regenerar por cima invalidaria as conferências. Como checagem de sanidade, a base gerada com a seed 42 fecha em R$ 104.826,73 de faturamento e ticket de R$ 174,71, perto dos R$ 106.304,16 / R$ 177,17 da publicada, com 54,0% dos pedidos com desconto (55,0% na original). Perto o bastante para confiar que as regras são as mesmas; diferente o bastante para eu não fingir que é a mesma base.

Se você trabalha com varejo e quer trocar ideia sobre desconto que não traz unidade, me chama — é o tipo de problema que eu gosto de destrinchar.

## E se a base mudar sem eu perceber?

Foi a pergunta depois do gerador: a base está versionada e os números do README foram conferidos nela, mas nada impedia uma edição futura — uma linha duplicada, um `valor_total` digitado errado — de passar em silêncio e deixar o dashboard mentindo com cara de certo.

Escrevi então o `python/testes_qualidade.py`, só com biblioteca padrão. Ele confere o que sustenta as conclusões: 600 vendas com `id_venda` de 1 a 600 sem repetir, nenhum campo vazio, canais/produtos/faixas de desconto dentro do domínio combinado, preço único por produto, datas dentro de set–nov/2026, `valor_total` fechando com preço × quantidade × (1 − desconto) linha a linha, e o total de R$ 106.304,16 que cito aqui em cima.

Teste que nunca falha não prova nada, então adulterei cópias da base de propósito: troquei um `valor_total` por 999,99 e dupliquei um `id_venda`. Nas duas, o script parou apontando a linha. Na base de verdade, passa limpo.

Uma decisão consciente: o total esperado está fixo no teste. Se um dia eu regenerar a base, o teste vai falhar — e é para falhar mesmo, me obrigando a reconferir cada número citado antes de atualizar a expectativa. Próximo passo aqui: fechar as conclusões do projeto.

## Fechando a lojinha: o que eu faria com isso

Juntando as peças: R$ 106.304,16 em 600 pedidos, ticket de R$ 177,17. WhatsApp (29,1% do faturamento) e site (28,2%) puxam a receita; a loja física fica com 20,5%. Tênis casual, mochila e calça jeans concentram a maior parte do valor.

O achado que muda decisão continua sendo o desconto: nos itens caros ele derruba o ticket de 13% a 17% sem trazer unidade a mais; nos baratos, acompanha um pouco mais de unidade. Se eu fosse o dono, testaria segurar o desconto acima de certo preço por algumas semanas, medindo conversão e ticket contra o período anterior, e manteria o desconto nos itens de entrada, onde ele parece trabalhar.

O que aprendi no caminho foi menos sobre varejo e mais sobre método: número citado precisa de base reproduzível (gerador com seed), de teste que falhe quando a base muda, e de cuidado para não chamar associação de causa. Base sintética, então nada aqui prova comportamento de cliente real — prova o raciocínio que eu levaria para a base de verdade.

Se você tem uma loja e desconfia que o desconto está só comendo margem, me chama no LinkedIn: a gente destrincha por produto antes de cortar qualquer coisa.
