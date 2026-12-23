"""Testes de qualidade da base da lojinha.

Roda com: python python/testes_qualidade.py (da raiz do projeto)

A ideia e simples: se a base mudar sem eu perceber (linha duplicada,
desconto fora da faixa, valor_total que nao fecha com preco x quantidade),
o teste falha alto aqui, em vez de o dashboard mostrar numero errado
em silencio. So biblioteca padrao, sem dependencia para instalar.
"""
import csv
from datetime import date
from pathlib import Path

CAMINHO = Path(__file__).parent.parent / "dados" / "vendas.csv"
with open(CAMINHO, newline="", encoding="utf-8") as f:
    linhas = list(csv.DictReader(f))

# Volume e chave: 600 vendas, id de 1 a 600 sem repetir nem faltar.
assert len(linhas) == 600, f"esperava 600 vendas, veio {len(linhas)}"
ids = sorted(int(r["id_venda"]) for r in linhas)
assert ids == list(range(1, 601)), "id_venda duplicado ou faltando"

# Nada vazio: campo em branco vira soma errada la na frente.
for r in linhas:
    assert all(v.strip() for v in r.values()), f"campo vazio em {r}"

# Dominios fechados: canal, produto e faixa de desconto sao os combinados.
assert {r["canal"] for r in linhas} == {"loja", "instagram", "whatsapp", "site"}
assert {r["produto"] for r in linhas} == {
    "Bone", "Calca jeans", "Camiseta basica",
    "Mochila", "Tenis casual", "Vestido floral",
}
assert {float(r["desconto_pct"]) for r in linhas} <= {0, 5, 10, 15}

# Preco fixo por produto: se um dia o preco mudar, quero decidir isso
# de proposito e atualizar aqui, nao descobrir pelo ticket medio.
precos = {}
for r in linhas:
    precos.setdefault(r["produto"], set()).add(float(r["preco_unitario"]))
assert all(len(v) == 1 for v in precos.values()), f"produto com 2 precos: {precos}"

# Datas validas dentro do periodo da base (set a nov/2026).
for r in linhas:
    d = date.fromisoformat(r["data"])
    assert date(2026, 9, 1) <= d <= date(2026, 11, 29), r

# A conta que sustenta tudo: valor_total = preco x qtd x (1 - desconto).
for r in linhas:
    assert 1 <= int(r["quantidade"]) <= 3, r
    esperado = (float(r["preco_unitario"]) * int(r["quantidade"])
                * (1 - float(r["desconto_pct"]) / 100))
    assert abs(esperado - float(r["valor_total"])) < 0.02, r

# E o total que cito no README continua sendo o total da base.
total = round(sum(float(r["valor_total"]) for r in linhas), 2)
assert total == 106304.16, f"faturamento mudou: {total}"

print(f"ok: 600 vendas, ids 1-600, dominios fechados, "
      f"valor_total confere linha a linha, total R$ {total:,.2f}")
