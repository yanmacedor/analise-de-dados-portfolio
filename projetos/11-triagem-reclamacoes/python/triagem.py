"""Triagem auditável de reclamações: regra explícita antes de IA.

A ideia não é competir com um modelo de linguagem. É ter uma linha de
base que qualquer pessoa consegue auditar: cada decisão mostra quais
termos pontuaram, qual foi a margem para a segunda categoria e por que
o caso foi (ou não) mandado para revisão humana. Um modelo opaco só
entra depois, e tem que bater esta régua no mesmo conjunto rotulado.
"""
import csv
import unicodedata
from collections import Counter
from pathlib import Path

# Peso por termo: termo forte (2) decide sozinho; fraco (1) precisa de apoio.
REGRAS = {
    "cobranca": {"cobraram": 2, "cobrança": 2, "fatura": 2, "boleto": 2,
                 "reembolso": 2, "estorna": 2, "cartão": 1, "desconto": 1},
    "entrega": {"entrega": 2, "entregou": 2, "entregaram": 2, "rastreio": 2,
                "transportadora": 2, "pedido atrasou": 2, "pacote": 1, "prazo": 1},
    "produto": {"defeito": 2, "trincada": 2, "parou de funcionar": 2,
                "bateria": 1, "modelo diferente": 2, "troca": 1, "produto": 1},
    "atendimento": {"atendente": 2, "atendimento": 2, "suporte": 2,
                    "chamado": 1, "chamados": 1, "fila do chat": 2, "grosseiro": 2},
    "cancelamento": {"cancelar": 2, "cancelei": 2, "cancelamento": 2,
                     "encerrar o contrato": 2, "renovou": 2, "assinatura": 1},
}

# Termos que tiram o caso da fila automática, independente da categoria.
RISCO = ["procon", "processo", "urgente"]


def normalizar(texto: str) -> str:
    sem_acento = unicodedata.normalize("NFKD", texto.lower())
    return "".join(c for c in sem_acento if not unicodedata.combining(c))


REGRAS_NORM = {
    categoria: {normalizar(termo): peso for termo, peso in termos.items()}
    for categoria, termos in REGRAS.items()
}


def classificar(texto: str) -> dict:
    texto_norm = normalizar(texto)
    pontos = {}
    termos_achados = {}
    for categoria, termos in REGRAS_NORM.items():
        achados = [t for t in termos if t in texto_norm]
        termos_achados[categoria] = achados
        pontos[categoria] = sum(termos[t] for t in achados)

    ordenado = sorted(pontos.items(), key=lambda item: -item[1])
    melhor, pontos_melhor = ordenado[0]
    margem = pontos_melhor - ordenado[1][1]
    risco = [t for t in RISCO if t in texto_norm]

    # Revisão humana: empate/margem curta, nenhum termo, ou risco jurídico.
    revisao = bool(risco) or margem <= 1 or pontos_melhor == 0
    return {
        "categoria_prevista": melhor if pontos_melhor else "sem_categoria",
        "pontos": pontos_melhor,
        "margem": margem,
        "termos": ";".join(termos_achados[melhor]),
        "revisao_humana": "sim" if revisao else "nao",
        "motivo_revisao": ";".join(risco) if risco else ("margem_curta" if margem <= 1 else ""),
    }


def main() -> None:
    base = Path(__file__).resolve().parent.parent
    entrada = base / "dados" / "reclamacoes.csv"
    saida = base / "dados" / "triagem_resultado.csv"

    with entrada.open(encoding="utf-8") as arq:
        linhas = list(csv.DictReader(arq))

    resultados = []
    for linha in linhas:
        decisao = classificar(linha["texto"])
        resultados.append({**linha, **decisao,
                           "acertou": "sim" if decisao["categoria_prevista"] == linha["categoria_esperada"] else "nao"})

    with saida.open("w", newline="", encoding="utf-8") as arq:
        escritor = csv.DictWriter(arq, fieldnames=list(resultados[0]))
        escritor.writeheader()
        escritor.writerows(resultados)

    total = len(resultados)
    acertos = sum(r["acertou"] == "sim" for r in resultados)
    automaticos = [r for r in resultados if r["revisao_humana"] == "nao"]
    acertos_auto = sum(r["acertou"] == "sim" for r in automaticos)
    erros = Counter((r["categoria_esperada"], r["categoria_prevista"])
                    for r in resultados if r["acertou"] == "nao")

    print(f"total: {total}")
    print(f"acurácia geral: {acertos}/{total} = {acertos / total:.1%}")
    print(f"fila automática: {len(automaticos)}/{total} = {len(automaticos) / total:.1%}, "
          f"acurácia nela: {acertos_auto}/{len(automaticos)} = {acertos_auto / len(automaticos):.1%}")
    print(f"revisão humana: {total - len(automaticos)} casos")
    for categoria in sorted({r['categoria_esperada'] for r in resultados}):
        do_grupo = [r for r in resultados if r["categoria_esperada"] == categoria]
        certos = sum(r["acertou"] == "sim" for r in do_grupo)
        print(f"  {categoria}: {certos}/{len(do_grupo)} = {certos / len(do_grupo):.1%}")
    print("erros mais comuns (esperada -> prevista):")
    for (esperada, prevista), qtd in erros.most_common(5):
        print(f"  {esperada} -> {prevista}: {qtd}")


if __name__ == "__main__":
    main()
