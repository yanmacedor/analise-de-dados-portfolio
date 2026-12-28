# SLA de logística: a transportadora barata sai cara?

Base sintética rotulada, 2.400 entregas geradas com seed (`python/gerar_entregas.py`), três transportadoras fictícias e cinco regiões.

| Transportadora | Entregas | No prazo | Dias médios | Frete |
|---|---|---|---|---|
| Rapida | 939 | 94,2% | 2,82 | R$ 18 |
| Media | 843 | 88,5% | 3,17 | R$ 13 |
| Barata | 618 | 79,1% | 3,7 | R$ 9 |

Por região, Sul fecha 93,2% no prazo e Norte 82,7%. A leitura: economizar R$ 9 de frete por entrega custa 15 pontos de SLA. Se atraso gera reembolso, suporte e recompra perdida, a conta fecha rápido contra a barata, principalmente no Norte e Nordeste.

Limitação: regras da base são minhas, resultado mostra método. Numa operação real eu ligaria custo de atraso por pedido antes de renegociar contrato.

Trabalha com logística ou e-commerce? Me chama no LinkedIn para trocar ideia sobre SLA e custo total.

## Recorte por região

SQL em `sql/02_sla_regiao.sql`. Norte (82,7%) e Nordeste (87,2%) puxam o atraso; Sul fecha 93,2%. Antes de trocar transportadora no país inteiro, eu testaria a mais rápida só nessas duas regiões e mediria custo por entrega no prazo.

![Dashboard do projeto 07-sla-logistica](imagens/dashboard.png)
