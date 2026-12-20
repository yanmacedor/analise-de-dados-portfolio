# Dicionário e método

`atendimentos.csv`: 3.000 linhas, ago-nov/2026, sintético, sem pacientes reais. Colunas: data, turno (manha/tarde), especialidade (5), espera_min, faltou (0/1). Espera calculada só entre atendidos; falta usa todos os agendamentos.

## DAX (Power BI)
```dax
Espera Media = AVERAGE(atendimentos[espera_min])
Taxa de Faltas = DIVIDE(CALCULATE(COUNTROWS(atendimentos), atendimentos[faltou]=1), COUNTROWS(atendimentos))
```
Modelo: fato atendimentos, dimensões turno/especialidade/calendário.

## Limitações
Dados não identificam causa da espera (atraso, capacidade, agenda); base sintética.
