# Triagem de reclamações: regra auditável antes de IA

Todo mundo quer colocar IA para classificar reclamação. Eu quis começar
pelo contrário: uma regra simples, que qualquer pessoa consegue auditar,
para ter uma régua honesta antes de testar qualquer modelo opaco. Se um
modelo não bater esta linha de base no mesmo conjunto rotulado — e não
souber dizer por que decidiu — ele não entra na fila.

**Base sintética, rotulada:** 900 reclamações inventadas (seed 23 em
[`python/gerar_reclamacoes.py`](python/gerar_reclamacoes.py)), em cinco
categorias: cobrança, entrega, produto, atendimento e cancelamento.
De propósito, 18% dos textos citam um segundo assunto ("quero cancelar,
e ainda veio cobrança estranha"), porque reclamação real raramente vem
com um tema só. É nesses casos que a triagem erra — e eu queria ver o erro.

## Como a regra decide

Em [`python/triagem.py`](python/triagem.py), cada categoria tem termos
com peso (forte vale 2, fraco vale 1). A decisão grava os termos que
pontuaram e a **margem** para a segunda categoria. Vai para revisão
humana quem tem margem de 0 ou 1, nenhum termo reconhecido, ou termo de
risco (Procon, processo, urgente) — esse último independente do acerto,
porque caso jurídico não é decisão de fila automática.

## O que saiu

- **Acurácia geral: 92,4%** (832 de 900). Cobrança é a categoria mais
  fácil (99,2%); cancelamento, a mais difícil (80,6%) — quase sempre
  porque o texto de cancelar vem acompanhado de cobrança, e a regra
  segue o dinheiro.
- **A margem separa acerto de erro de verdade:** margem 0 acerta 59,1%,
  margem 1 acerta 75,6%, margem 2 já vai a 97,8% e margem 3+ não errou
  nesta base. Isso me deu um critério de corte defensável, não um chute.
- **Fila automática: 55,4% dos casos, com 98,8% de acerto nela.** Os
  outros 44,6% vão para humano — parte por margem curta (153 casos),
  parte por termo de risco (248). A regra até acertaria 84,5% desses,
  mas são justamente os casos em que errar custa mais.

Os erros mais comuns são confusões com cobrança (produto, cancelamento
e entrega virando cobrança, 8, 8 e 7 vezes). Faz sentido: "cobrança no
cartão" é uma frase forte, que aparece como segundo assunto e rouba a
decisão de textos fracos como "a bateria não dura".

## Decisões e limites

Escolhi regra explícita em vez de modelo porque o objetivo aqui é
auditoria: cada linha de [`dados/triagem_resultado.csv`](dados/triagem_resultado.csv)
mostra termos, pontos, margem e motivo da revisão, e o resumo sai em
SQL em [`sql/01_resumo_triagem.sql`](sql/01_resumo_triagem.sql). O limite
é óbvio e eu não escondo: os textos são templates meus, então a
acurácia mede a regra contra a minha própria escrita, não contra
cliente real. Com texto real viriam gíria, erro de digitação e ironia,
e a lista de termos precisaria ser aprendida dos dados, não escrita à mão.

O próximo passo que eu faria: rotular uma amostra real com duas pessoas
(medir concordância entre elas primeiro), rodar esta regra como régua e
só então comparar um modelo de linguagem no mesmo conjunto, olhando
principalmente a fila de margem curta.

Trabalha com atendimento, CX ou dados de reclamação? Me chama no
[LinkedIn](https://www.linkedin.com/in/yanfariasrodriguesmacedo) — quero
saber como vocês decidem o que a automação pode resolver sozinha.

![Dashboard do projeto 11-triagem-reclamacoes](imagens/dashboard.png)
