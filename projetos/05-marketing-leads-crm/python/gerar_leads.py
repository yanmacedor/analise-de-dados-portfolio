"""Gera base sintética de leads (marketing -> CRM) com seed fixa.
Funil: campanha (Meta/Google/LinkedIn) -> lead -> MQL -> SQL -> oportunidade -> ganho.
Nomes de empresas fictícios; nenhum dado real de Salesforce ou plataforma de anúncio."""
import csv, random, pathlib
rng = random.Random(7)
canais = [("Meta Ads", .42, 38), ("Google Ads", .33, 64), ("LinkedIn Ads", .15, 118), ("Organico", .10, 0)]
segmentos = ["varejo", "saude", "educacao", "servicos", "industria"]
rows = []
for i in range(1, 1801):
    canal, _, cpl = rng.choices(canais, weights=[c[1] for c in canais])[0]
    seg = rng.choice(segmentos)
    score = max(0, min(100, int(rng.gauss(55 + (12 if canal == "LinkedIn Ads" else 0) - (8 if canal == "Meta Ads" else 0), 18))))
    mql = score >= 60
    sql = mql and rng.random() < .62
    opp = sql and rng.random() < .55
    ganho = opp and rng.random() < .34
    valor = round(rng.uniform(2400, 18000), 2) if ganho else 0
    mes = rng.choice(["2026-09", "2026-10", "2026-11"])
    rows.append(dict(id_lead=i, mes=mes, canal=canal, segmento=seg, custo_lead=cpl,
                     score=score, mql=int(mql), sql=int(sql), oportunidade=int(opp),
                     ganho=int(ganho), valor_ganho=valor))
out = pathlib.Path(__file__).parent.parent / "dados" / "leads.csv"
with out.open("w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=rows[0].keys()); w.writeheader(); w.writerows(rows)
print(len(rows), "leads ->", out)
