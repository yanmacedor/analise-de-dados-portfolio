"""Gera uma base sintética de vendas equivalente à do projeto 01.

Por que este script existe: a base publicada em dados/vendas.csv foi gerada
antes de eu versionar o gerador, então ela continua sendo a referência dos
números citados no README (não regenero por cima para não invalidar as
análises já conferidas). Este script reproduz o mesmo esquema e as mesmas
regras — produtos, preços fixos, canais, faixas de desconto — com as
proporções calibradas a partir da base publicada. Com a mesma seed, a
saída é sempre idêntica; trocando a seed, sai outra base comparável.

Uso (da raiz do projeto):
    python python/gerar_base.py                 # seed 42, dados/vendas_gerada.csv
    python python/gerar_base.py --seed 7 --saida /tmp/outra_base.csv

Só biblioteca padrão, sem dependência externa.
"""

import argparse
import csv
import random
from datetime import date, timedelta
from pathlib import Path

# Preço fixo por produto, igual ao da base publicada.
PRODUTOS = {
    "Camiseta basica": 49.90,
    "Bone": 39.90,
    "Calca jeans": 129.90,
    "Vestido floral": 119.90,
    "Mochila": 149.90,
    "Tenis casual": 199.90,
}

# Pesos calibrados pelas proporções observadas nas 600 vendas publicadas
# (site 174, whatsapp 162, instagram 136, loja 128). Não são "verdade de
# mercado": são só o desenho desta base sintética.
CANAIS = ["site", "whatsapp", "instagram", "loja"]
PESOS_CANAL = [0.29, 0.27, 0.23, 0.21]

# Quantidade por pedido: 1 domina (357/600), 2 e 3 dividem o resto.
QUANTIDADES = [1, 2, 3]
PESOS_QTD = [0.60, 0.19, 0.21]

# Desconto: 45% dos pedidos sem desconto; o resto entre 5%, 10% e 15%.
DESCONTOS = [0, 5, 10, 15]
PESOS_DESCONTO = [0.45, 0.20, 0.19, 0.16]

INICIO = date(2026, 9, 1)
FIM = date(2026, 11, 30)
N_VENDAS = 600


def gerar(seed: int) -> list[dict]:
    rng = random.Random(seed)
    dias = (FIM - INICIO).days
    vendas = []
    for id_venda in range(1, N_VENDAS + 1):
        produto = rng.choice(list(PRODUTOS))
        preco = PRODUTOS[produto]
        quantidade = rng.choices(QUANTIDADES, weights=PESOS_QTD)[0]
        desconto = rng.choices(DESCONTOS, weights=PESOS_DESCONTO)[0]
        valor_total = round(quantidade * preco * (1 - desconto / 100), 2)
        vendas.append(
            {
                "id_venda": id_venda,
                "data": (INICIO + timedelta(days=rng.randint(0, dias))).isoformat(),
                "produto": produto,
                "canal": rng.choices(CANAIS, weights=PESOS_CANAL)[0],
                "quantidade": quantidade,
                "preco_unitario": preco,
                "desconto_pct": desconto,
                "valor_total": valor_total,
            }
        )
    # A base publicada vem ordenada por data, com os ids fora de ordem —
    # sinal de que foi gerada e depois ordenada. Mantenho o mesmo formato.
    vendas.sort(key=lambda v: (v["data"], v["id_venda"]))
    return vendas


def conferir(vendas: list[dict]) -> None:
    """Falha alto se alguma regra da base for quebrada."""
    assert len(vendas) == N_VENDAS
    assert len({v["id_venda"] for v in vendas}) == N_VENDAS, "id duplicado"
    for v in vendas:
        esperado = round(
            v["quantidade"] * v["preco_unitario"] * (1 - v["desconto_pct"] / 100), 2
        )
        assert abs(v["valor_total"] - esperado) < 0.01, f"valor_total diverge: {v}"
        assert v["preco_unitario"] == PRODUTOS[v["produto"]]
        assert INICIO.isoformat() <= v["data"] <= FIM.isoformat()


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument(
        "--saida",
        type=Path,
        default=Path(__file__).resolve().parent.parent / "dados" / "vendas_gerada.csv",
    )
    args = parser.parse_args()

    vendas = gerar(args.seed)
    conferir(vendas)

    args.saida.parent.mkdir(parents=True, exist_ok=True)
    with args.saida.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(vendas[0]))
        writer.writeheader()
        writer.writerows(vendas)

    faturamento = sum(v["valor_total"] for v in vendas)
    com_desconto = sum(1 for v in vendas if v["desconto_pct"] > 0)
    print(f"seed={args.seed}  vendas={len(vendas)}  -> {args.saida}")
    print(f"faturamento: R$ {faturamento:,.2f}  ticket: R$ {faturamento / len(vendas):,.2f}")
    print(f"pedidos com desconto: {com_desconto} ({com_desconto / len(vendas):.1%})")


if __name__ == "__main__":
    main()
