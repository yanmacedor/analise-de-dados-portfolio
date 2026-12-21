"""Baixa o arquivo das 4 ultimas semanas da ANP e filtra Salvador/BA."""
import csv, io, statistics, urllib.request

URL = "https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/arquivos/shpc/qus/ultimas-4-semanas-gasolina-etanol.csv"

def main():
    texto = urllib.request.urlopen(URL).read().decode("utf-8-sig")
    linhas = list(csv.DictReader(io.StringIO(texto), delimiter=";"))
    sal = [r for r in linhas if r["Estado - Sigla"] == "BA" and r["Municipio"].strip().upper() == "SALVADOR"]
    for produto in ["ETANOL", "GASOLINA", "GASOLINA ADITIVADA"]:
        precos = [float(r["Valor de Venda"].replace(",", ".")) for r in sal if r["Produto"] == produto]
        if precos:
            print(produto, len(precos), "media", round(statistics.mean(precos), 3),
                  "mediana", round(statistics.median(precos), 3), "min", min(precos), "max", max(precos))

if __name__ == "__main__":
    main()
