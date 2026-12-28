# Turnover de 90 dias: onde a gente perde gente cedo?

Contratar é caro, mas o que mais me chama atenção é quem sai antes de
completar três meses: a vaga reabre, o treinamento se perde e o time que
ficou absorve o trabalho. Quis exercitar essa leitura do jeito que eu
faria para um RH — por coorte de admissão, sem cair na armadilha de
contar quem ainda nem teve 90 dias de casa.

**Base sintética, rotulada:** 1.200 admissões inventadas entre jul/2025 e
jun/2026, geradas com seed fixa em [`python/gerar_base.py`](python/gerar_base.py)
(corte em 30/09/2026, para toda admissão já ter a janela completa).
Os parâmetros são premissa minha; os números abaixo são o que sai da base,
recalculados em [`sql/01_saida_90_dias.sql`](sql/01_saida_90_dias.sql).

## O que a base mostra

- **252 de 1.200 (21,0%) saíram até o dia 90.** E saíram rápido: mediana
  de 22 dias, com 63,1% dessas saídas já no primeiro mês. Se o problema
  fosse "a pessoa não se adaptou ao longo do trimestre", a curva seria
  mais espalhada — aqui ela grita primeiras semanas.
- **Turno da noite é o recorte mais pesado:** 37,1% de saída em 90 dias
  (53 de 143), contra 17,8% no horário comercial. Vale dentro das duas
  áreas que têm turno: Atendimento à noite 37,5%, Operações à noite 36,6%.
- **Área importa, mas menos que o turno:** Atendimento 28,9% e Operações
  23,4% puxam a média; Tecnologia (7,7%) e Administrativo (8,9%) quase
  não perdem gente cedo nesta base.
- **Canal de contratação também separa:** site de vagas 25,9% de saída
  precoce, indicação 16,6%, processo interno 13,7%. Não leio isso como
  "indicação causa retenção" — quem indica tende a contar como o trabalho
  é de verdade antes, e quem vem por dentro já conhece a casa. É hipótese
  para investigar, não conclusão.

## O que eu faria com isso numa empresa real

Antes de qualquer plano, eu cruzaria com o que esta base não tem: gestor,
unidade, salário de fato (a faixa aqui foi sorteada independente da área,
de propósito, para eu não fingir um efeito que não modelei) e motivo de
saída da entrevista de desligamento. Com o que tenho, a primeira conversa
seria sobre as primeiras quatro semanas do turno da noite em Atendimento
e Operações — escala, transporte, treinamento de quem entra de madrugada —
porque é onde volume e taxa se encontram.

Limitação honesta: é uma base inventada para treinar o método. O método —
coorte madura, janela fixa de 90 dias, taxa sempre com o denominador do
lado — é o que eu levaria para dados reais.

Trabalha com people analytics ou BI de RH? Me chama no
[LinkedIn](https://www.linkedin.com/in/yanfariasrodriguesmacedo) — quero
comparar como vocês definem essa janela.

![Dashboard do projeto 09-turnover-90-dias](imagens/dashboard.png)
