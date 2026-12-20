# Ambulatório: por que a tarde espera mais?


![Dashboard: espera no ambulatório aumenta à tarde em todas as especialidades](imagens/dashboard.png)


Dados sintéticos, sem nenhum paciente real. Simulei 3.000 agendamentos de agosto a novembro de 2026 em cinco especialidades, com tempo de espera em minutos e marcação de falta.

## O que eu olhei

- **Espera média de 44,2 minutos** (mediana de 44) entre quem foi atendido.
- **Turno é o problema:** de manhã a espera média é de 36,7 minutos; à tarde sobe para 51,6. São quase 15 minutos a mais, todo dia.
- **Faltas:** 13,6% dos agendamentos não compareceram, bem parecido entre especialidades (12,8% a 14,1%). Não é uma especialidade específica, é do processo inteiro.

A base está em `dados/atendimentos.csv` e as consultas em `sql/`.

## Análise: o que vi, o que aprendi e como eu atacaria o problema

O que vi: a espera não piora por especialidade, piora por horário. Isso aponta para acúmulo ao longo do dia: atraso da manhã empurra a tarde, e a agenda da tarde já nasce cheia. A falta de 13,6% agrava, porque vaga vazia de manhã vira encaixe à tarde.

O que aprendi fazendo: separar média por turno mudou a leitura inteira. No total, 44 minutos parece "ruim, mas igual pra todo mundo". Por turno, aparece onde agir. Também notei que falta parecida em tudo indica lembrete e confirmação fracos, não desinteresse por uma especialidade.

Como eu solucionaria: três frentes simples. Primeiro, confirmar presença na véspera por mensagem e liberar a vaga de quem não confirma, com lista de espera para preencher. Segundo, proteger o começo da tarde com dois horários de respiro na agenda, para o atraso da manhã não cascatear. Terceiro, acompanhar toda semana espera média por turno e taxa de falta num painel curto, com meta pública para a equipe. Se a sua clínica ou hospital sofre com espera e falta, me chama no LinkedIn que eu detalho como faria esse acompanhamento com os dados que vocês já têm.
