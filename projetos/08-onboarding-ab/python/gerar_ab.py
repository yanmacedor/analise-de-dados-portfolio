"""Teste A/B sintético de onboarding, seed fixa."""
import csv,random,pathlib
rng=random.Random(21);rows=[]
for i in range(1,3001):
 grupo="B_novo" if i%2==0 else "A_atual"
 p=.34 if grupo=="B_novo" else .29
 ativou=rng.random()<p
 rows.append(dict(id_usuario=i,grupo=grupo,ativou=int(ativou),dias_ate_ativar=rng.randint(0,6) if ativou else ""))
out=pathlib.Path(__file__).parent.parent/"dados"/"ab.csv"
with out.open("w",newline="") as f:
 w=csv.DictWriter(f,fieldnames=rows[0].keys());w.writeheader();w.writerows(rows)
for g in ["A_atual","B_novo"]:
 r=[x for x in rows if x['grupo']==g];print(g,len(r),round(sum(x['ativou'] for x in r)/len(r)*100,1))
