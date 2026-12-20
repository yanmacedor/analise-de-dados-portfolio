"""Desconto ajuda a vender mais itens ou só reduz o ticket?

Nas consultas SQL eu vi que a quantidade por pedido quase não mudava
com desconto, mas fiquei com a dúvida: e se o desconto estivesse
concentrado nos produtos baratos? Aí o ticket menor seria efeito do
mix, não do desconto. Este script separa as duas coisas cruzando
desconto com produto.

Base sintética (dados/vendas.csv), gerada para estudo.
Rode da raiz do projeto: python python/analise_desconto.py
"""

from pathlib import Path

import pandas as pd

BASE = Path(__file__).resolve().parent.parent / "dados" / "vendas.csv"


def carregar() -> pd.DataFrame:
    df = pd.read_csv(BASE, parse_dates=["data"])
    # Conferência rápida: valor_total tem que bater com qtd x preço - desconto
    esperado = (
        df["quantidade"] * df["preco_unitario"] * (1 - df["desconto_pct"] / 100)
    ).round(2)
    divergencias = (esperado - df["valor_total"]).round(2).abs().gt(0.01).sum()
    print(f"Pedidos: {len(df)} | divergências no valor_total: {divergencias}")
    df["com_desconto"] = df["desconto_pct"] > 0
    return df


def resumo_por_desconto(df: pd.DataFrame) -> None:
    print("\n== Por faixa de desconto ==")
    resumo = df.groupby("desconto_pct").agg(
        pedidos=("id_venda", "count"),
        qtd_media=("quantidade", "mean"),
        ticket_medio=("valor_total", "mean"),
        faturamento=("valor_total", "sum"),
    )
    print(resumo.round(2).to_string())


def desconto_por_produto(df: pd.DataFrame) -> None:
    print("\n== Desconto dentro de cada produto ==")
    # Se o efeito fosse só mix, dentro do mesmo produto a quantidade
    # deveria subir com desconto. É isso que esta tabela testa.
    tabela = (
        df.groupby(["produto", "com_desconto"])
        .agg(
            pedidos=("id_venda", "count"),
            qtd_media=("quantidade", "mean"),
            ticket_medio=("valor_total", "mean"),
        )
        .round(2)
    )
    print(tabela.to_string())

    print("\n== % de pedidos com desconto, por produto ==")
    participacao = (
        df.groupby("produto")["com_desconto"].mean().mul(100).round(1).sort_values(ascending=False)
    )
    print(participacao.to_string())


def evolucao_mensal(df: pd.DataFrame) -> None:
    print("\n== Mês a mês ==")
    df = df.assign(mes=df["data"].dt.to_period("M").astype(str))
    mensal = df.groupby("mes").agg(
        pedidos=("id_venda", "count"),
        faturamento=("valor_total", "sum"),
        ticket_medio=("valor_total", "mean"),
        pct_com_desconto=("com_desconto", lambda s: round(s.mean() * 100, 1)),
    )
    print(mensal.round(2).to_string())


if __name__ == "__main__":
    vendas = carregar()
    resumo_por_desconto(vendas)
    desconto_por_produto(vendas)
    evolucao_mensal(vendas)
