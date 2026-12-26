"""Base sintética de entregas com seed: SLA por transportadora e região."""
import csv, random, pathlib
rng=random.Random(11)
transp=[("Rapida",.96,18),("Media",.91,13),("Barata",.82,9)]
regioes=["Nordeste","Sudeste","Sul","Centro-Oeste","Norte"]
rows=[]
for i in range(1,2401):
 t,prazo,custo=rng.choices(transp,weights=[.4,.35,.25])[0]
 reg=rng.choice(regioes); ajuste=-.07 if reg=="Norte" else -.03 if reg=="Nordeste" else 0
 no_prazo=rng.random()<prazo+ajuste
 dias=rng.randint(1,4) if no_prazo else rng.randint(5,11)
 rows.append(dict(id_entrega=i,transportadora=t,regiao=reg,custo_frete=custo,dias=dias,no_prazo=int(no_prazo)))
out=pathlib.Path(__file__).parent.parent/"dados"/"entregas.csv"
with out.open("w",newline="") as f:
 w=csv.DictWriter(f,fieldnames=rows[0].keys());w.writeheader();w.writerows(rows)
print(len(rows))
