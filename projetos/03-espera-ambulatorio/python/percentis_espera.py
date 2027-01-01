"""A média esconde a cauda: percentis da espera no ambulatório.

Na primeira leitura eu comparei a espera média por turno (manhã x tarde).
Média, porém, mistura quem esperou 10 minutos com quem esperou 2 horas.
Aqui eu olho a distribuição de quem foi atendido: mediana (p50), p90, p95
e a fatia que passou de 60 minutos, por turno e por especialidade.

Base sintética (dados/atendimentos.csv), sem paciente real.
Só biblioteca padrão: python3 percentis_espera.py
"""

import csv
import math
from collections import defaultdict
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent / "dados" / "atendimentos.csv"


def percentil(valores, p):
    """Percentil por interpolação linear (mesmo método do numpy 'linear')."""
    ordenados = sorted(valores)
    if len(ordenados) == 1:
        return float(ordenados[0])
    pos = (len(ordenados) - 1) * p / 100
    baixo = math.floor(pos)
    alto = math.ceil(pos)
    if baixo == alto:
        return float(ordenados[int(pos)])
    return ordenados[baixo] + (ordenados[alto] - ordenados[baixo]) * (pos - baixo)


def resumo(rotulo, esperas):
    acima_60 = 100.0 * sum(1 for e in esperas if e > 60) / len(esperas)
    print(
        f"{rotulo:<18} n={len(esperas):>5}  média={sum(esperas) / len(esperas):5.1f}  "
        f"p50={percentil(esperas, 50):5.1f}  p90={percentil(esperas, 90):5.1f}  "
        f"p95={percentil(esperas, 95):5.1f}  máx={max(esperas):>3}  "
        f">60min={acima_60:4.1f}%"
    )


def main():
    por_turno = defaultdict(list)
    por_especialidade = defaultdict(list)
    todas = []

    with BASE.open(newline="", encoding="utf-8") as f:
        for linha in csv.DictReader(f):
            if int(linha["faltou"]) == 1:
                continue  # quem faltou não esperou; espera só de quem foi atendido
            espera = int(linha["espera_min"])
            todas.append(espera)
            por_turno[linha["turno"]].append(espera)
            por_especialidade[linha["especialidade"]].append(espera)

    print(f"Atendidos: {len(todas)}")
    resumo("geral", todas)
    print("\nPor turno")
    for turno in sorted(por_turno):
        resumo(turno, por_turno[turno])
    print("\nPor especialidade")
    for especialidade in sorted(por_especialidade):
        resumo(especialidade, por_especialidade[especialidade])


if __name__ == "__main__":
    main()
