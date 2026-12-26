"""Custo por 1.000 km a partir das medias da ANP ja publicadas neste projeto.

Janela: 23/11 a 16/12/2026, Salvador/BA (204 coletas; ver README).
Nao baixa dado novo: a ideia e traduzir a paridade para reais por distancia,
tratando o limiar como parametro, porque ele varia por carro.

Premissa ilustrativa, nao e o consumo de um carro especifico:
gasolina a 11 km/L. O consumo no etanol entra como razao desse valor
(68%, 70%, 73% ou 75%). O preco de equilibrio do etanol nao depende
dos 11 km/L, so da razao: equilibrio = preco_gasolina * razao.
"""

PRECO_ETANOL_MEDIO = 4.70      # R$/L, media das 52 coletas
PRECO_GASOLINA_MEDIO = 6.37    # R$/L, media das 76 coletas
ETANOL_MAIS_BARATO = 4.21      # R$/L, minimo observado na janela
ETANOL_COSTA_AZUL = 4.45       # R$/L, media do bairro na amostra
CONSUMO_GASOLINA = 11.0        # km/L, premissa ilustrativa
RAZOES = (0.68, 0.70, 0.73, 0.75)


def custo_1000km(preco_litro, km_por_litro):
    return 1000 / km_por_litro * preco_litro


def main():
    custo_gasolina = custo_1000km(PRECO_GASOLINA_MEDIO, CONSUMO_GASOLINA)
    print(f"Gasolina a R$ {PRECO_GASOLINA_MEDIO:.2f}/L e {CONSUMO_GASOLINA:.0f} km/L: "
          f"R$ {custo_gasolina:.2f} por 1.000 km")
    print()
    print(f"{'razao':>6} {'km/L etanol':>12} {'equilibrio R$/L':>16} "
          f"{'custo etanol':>13} {'diferenca':>10}")
    for razao in RAZOES:
        km_l = CONSUMO_GASOLINA * razao
        equilibrio = PRECO_GASOLINA_MEDIO * razao
        custo = custo_1000km(PRECO_ETANOL_MEDIO, km_l)
        print(f"{razao:>6.0%} {km_l:>12.2f} {equilibrio:>16.2f} "
              f"{custo:>13.2f} {custo - custo_gasolina:>+10.2f}")
    print()
    for rotulo, preco in (("etanol medio da cidade", PRECO_ETANOL_MEDIO),
                          ("media da Costa Azul", ETANOL_COSTA_AZUL),
                          ("posto mais barato da amostra", ETANOL_MAIS_BARATO)):
        paridade = preco / PRECO_GASOLINA_MEDIO
        print(f"{rotulo}: R$ {preco:.2f}/L, paridade de {paridade:.1%} "
              f"contra a gasolina media")


if __name__ == "__main__":
    main()
