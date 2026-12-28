# Pix PJ x boleto: o boleto morreu? Os números do BCB dizem que não

Tema da fila de projetos: comparar Pix de pessoa jurídica com boleto usando dados públicos do Banco Central. Primeira olhada, só com agregados publicados, sem inventar microdado.

O que o BCB reporta: em 2025, 43% das transações Pix foram de pessoa física para empresa (P2B), contra 6% em 2020; usuários PJ somaram 12,8 milhões em 2025. Em valor, o peso é B2B: 47% do movimentado em 2025. E o boleto segue gigante: 4,08 bilhões de boletos de cobrança pagos em 2025, R$ 6,46 trilhões (SILOC, todos os pagadores, não só B2B).

Leitura inicial: Pix virou meio de pagamento do varejo (mediana P2B de R$ 25 na amostra de 2025 do BCB), enquanto boleto sustenta cobrança com vencimento, prazo e conciliação. Para uma empresa, a pergunta não é "qual substitui qual", e sim qual mistura reduz inadimplência e custo por recebimento.

Fontes: Relatório de Gestão do Pix 2023-2025 e Estatísticas de Meios de Pagamentos do BCB. Próximo passo: baixar a série mensal aberta e montar a comparação mês a mês.

Trabalha com cobrança ou tesouraria e quer trocar ideia sobre mix Pix/boleto? Me chama no LinkedIn.

## Ticket médio do boleto

Com os agregados de 2025, o boleto médio fecha em torno de R$ 1.583 (R$ 6,46 trilhões / 4,08 bilhões), contra mediana P2B do Pix de R$ 25. São usos diferentes: Pix no varejo de ticket baixo, boleto na cobrança de ticket alto com vencimento. Os agregados estão em `dados/agregados_bcb.csv` com fonte por linha.

![Dashboard do projeto 06-pix-pj-boleto](imagens/dashboard.png)
