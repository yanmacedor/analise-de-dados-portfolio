# Ambulatório: por que a tarde espera mais?


![Dashboard: espera no ambulatório aumenta à tarde em todas as especialidades](imagens/dashboard.png)


Dados sintéticos, sem nenhum paciente real. Simulei 3.000 agendamentos de agosto a novembro de 2026 em cinco especialidades, com tempo de espera em minutos e marcação de falta.

## O que eu olhei

- **Espera média de 44,2 minutos** (mediana de 44) entre quem foi atendido.
- **Turno é o problema:** de manhã a espera média é de 36,7 minutos; à tarde sobe para 51,6. São quase 15 minutos a mais, todo dia.
- **Faltas:** 13,6% dos agendamentos não compareceram, bem parecido entre especialidades (12,8% a 14,1%). Não é uma especialidade específica, é do processo inteiro.

A base está em `dados/atendimentos.csv` e as consultas em `sql/`.

## E quem espera muito mais que a média?

Média mistura quem esperou 10 minutos com quem esperou quase 2 horas, então rodei os percentis de quem foi atendido (`python/percentis_espera.py`, só biblioteca padrão; conferi os números por um segundo método antes de escrever aqui):

| recorte | atendidos | média | p50 | p90 | p95 | acima de 60 min |
|---|---|---|---|---|---|---|
| manhã | 1.290 | 36,7 | 36 | 61 | 68 | 10,4% |
| tarde | 1.302 | 51,6 | 51 | 74,9 | 80 | 30,3% |

O que me chamou atenção não foi a média, foi a cauda: à tarde, quase 1 em cada 3 atendidos passou de uma hora esperando, o triplo da manhã. E não é uma especialidade puxando o número: o p90 fica entre 67 e 71 minutos nas cinco, bem parecido. Ou seja, o problema da tarde não é um consultório específico, é o turno inteiro deslizando. Se eu fosse acompanhar isso num painel, trocaria a "espera média" por "% acima de 60 minutos por turno": é o número que o paciente sente e o que menos se esconde atrás de um dia bom.

## Análise: o que vi, o que aprendi e como eu atacaria o problema

O que vi: a espera não piora por especialidade, piora por horário. Isso aponta para acúmulo ao longo do dia: atraso da manhã empurra a tarde, e a agenda da tarde já nasce cheia. A falta de 13,6% agrava, porque vaga vazia de manhã vira encaixe à tarde.

O que aprendi fazendo: separar média por turno mudou a leitura inteira. No total, 44 minutos parece "ruim, mas igual pra todo mundo". Por turno, aparece onde agir. Também notei que falta parecida em tudo indica lembrete e confirmação fracos, não desinteresse por uma especialidade.

Como eu solucionaria: três frentes simples. Primeiro, confirmar presença na véspera por mensagem e liberar a vaga de quem não confirma, com lista de espera para preencher. Segundo, proteger o começo da tarde com dois horários de respiro na agenda, para o atraso da manhã não cascatear. Terceiro, acompanhar toda semana espera média por turno e taxa de falta num painel curto, com meta pública para a equipe. Se a sua clínica ou hospital sofre com espera e falta, me chama no LinkedIn que eu detalho como faria esse acompanhamento com os dados que vocês já têm.
