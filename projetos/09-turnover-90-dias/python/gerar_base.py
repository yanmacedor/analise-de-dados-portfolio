"""Base sintética de admissões para estudar saída nos primeiros 90 dias.

Não é dado de empresa nenhuma: inventei os parâmetros para exercitar a
pergunta que RH costuma fazer — onde a gente perde gente cedo demais?
Seed fixa (11) para qualquer pessoa reproduzir o mesmo CSV.

Desenho: 1.200 admissões entre jul/2025 e jun/2026, corte em 30/09/2026
(assim todo mundo já teve os 90 dias de janela; ninguém entra "censurado"
na conta). A probabilidade de sair cedo varia por área, turno e canal de
contratação — é premissa minha, não achado. O achado é o que sai da base.
"""

import csv
import pathlib
import random
from datetime import date, timedelta

rng = random.Random(11)

AREAS = {
    # área: (peso na contratação, prob. base de sair até 90 dias)
    "Operações": (0.34, 0.22),
    "Atendimento": (0.26, 0.26),
    "Comercial": (0.18, 0.18),
    "Tecnologia": (0.12, 0.08),
    "Administrativo": (0.10, 0.10),
}
TURNOS = {"Comercial": 0.0, "Tarde": 0.03, "Noite": 0.09}
CANAIS = {"Indicação": -0.05, "Site de vagas": 0.02, "Consultoria": 0.0, "Processo interno": -0.03}
FAIXAS = ["Até R$ 2,5 mil", "R$ 2,5–4 mil", "R$ 4–7 mil", "Acima de R$ 7 mil"]


def escolher(pesos):
    return rng.choices(list(pesos), weights=list(pesos.values()))[0]


linhas = []
inicio = date(2025, 7, 1)
for i in range(1, 1201):
    area = rng.choices(list(AREAS), weights=[v[0] for v in AREAS.values()])[0]
    # Turno só faz sentido fora do horário comercial em Operações/Atendimento.
    if area in ("Operações", "Atendimento"):
        turno = rng.choices(list(TURNOS), weights=[0.55, 0.25, 0.20])[0]
    else:
        turno = "Comercial"
    canal = rng.choices(list(CANAIS), weights=[0.30, 0.40, 0.18, 0.12])[0]
    admissao = inicio + timedelta(days=rng.randint(0, 364))

    p_sair = AREAS[area][1] + TURNOS[turno] + CANAIS[canal]
    p_sair = min(max(p_sair, 0.02), 0.60)
    saiu_cedo = rng.random() < p_sair

    desligamento = ""
    if saiu_cedo:
        # Saída concentrada nas primeiras semanas, não uniforme nos 90 dias.
        dias = min(90, int(rng.expovariate(1 / 32)) + 1)
        desligamento = (admissao + timedelta(days=dias)).isoformat()
    elif rng.random() < 0.10:
        # Uma parte sai depois dos 90 dias, ainda dentro do corte.
        dias = rng.randint(91, 400)
        data_saida = admissao + timedelta(days=dias)
        if data_saida <= date(2026, 9, 30):
            desligamento = data_saida.isoformat()

    linhas.append(
        {
            "id_colaborador": i,
            "data_admissao": admissao.isoformat(),
            "area": area,
            "turno": turno,
            "canal_contratacao": canal,
            "faixa_salarial": rng.choice(FAIXAS),
            "data_desligamento": desligamento,
        }
    )

saida = pathlib.Path(__file__).parent.parent / "dados" / "admissoes.csv"
with saida.open("w", newline="", encoding="utf-8") as f:
    escritor = csv.DictWriter(f, fieldnames=linhas[0].keys())
    escritor.writeheader()
    escritor.writerows(linhas)

print(f"{len(linhas)} admissões gravadas em {saida.name}")
