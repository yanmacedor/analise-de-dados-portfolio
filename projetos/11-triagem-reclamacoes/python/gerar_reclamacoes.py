"""Gera reclamações sintéticas para estudar triagem auditável.

Base inventada, sem cliente nem pessoa real. Seed fixa para reproduzir
o mesmo arquivo. Parte dos textos mistura um segundo assunto de propósito:
reclamação real raramente vem com um tema só, e é aí que a triagem erra.
"""
import csv
import random
from datetime import date, timedelta
from pathlib import Path

SEED = 23
N = 900

MODELOS = {
    "cobranca": [
        "Cobraram duas vezes no meu cartão e ninguém estorna",
        "Veio um valor a mais na fatura que eu não reconheço",
        "Paguei o boleto e mesmo assim consta em aberto",
        "O desconto prometido não entrou na cobrança",
        "Quero o reembolso do valor cobrado indevidamente",
    ],
    "entrega": [
        "Meu pedido atrasou de novo e o rastreio não atualiza",
        "A transportadora disse que entregou, mas não chegou nada",
        "Prazo de entrega era sexta e já passou uma semana",
        "O pacote voltou para o centro de distribuição sem aviso",
        "Entregaram no endereço errado e fecharam o chamado",
    ],
    "produto": [
        "O produto parou de funcionar com duas semanas de uso",
        "Veio com a tela trincada dentro da caixa",
        "A bateria não dura nem metade do anunciado",
        "Chegou um modelo diferente do que eu comprei",
        "O item apresenta defeito e quero a troca",
    ],
    "atendimento": [
        "Fiquei 40 minutos na fila do chat e desligaram",
        "O atendente foi grosseiro e não resolveu nada",
        "Já abri três chamados e ninguém responde",
        "Cada atendente passa uma informação diferente",
        "O suporte encerrou meu caso sem me avisar",
    ],
    "cancelamento": [
        "Quero cancelar a assinatura e não acho onde",
        "Cancelei mês passado e continuam me cobrando",
        "Pedi o cancelamento e me jogaram para outra fila",
        "Não quero renovar, mas o plano renovou sozinho",
        "Preciso encerrar o contrato sem multa indevida",
    ],
}

# Frases de um segundo assunto, coladas em parte dos textos.
MISTURA = {
    "cobranca": "e ainda veio cobrança estranha no cartão",
    "entrega": "fora que a entrega atrasou bastante",
    "produto": "e o produto ainda veio com defeito",
    "atendimento": "e o atendimento não ajudou em nada",
    "cancelamento": "estou pensando em cancelar tudo",
}

URGENCIA = [""] * 8 + [" Vou procurar o Procon.", " Isso já virou processo.", " É urgente, uso para trabalhar."]


def main() -> None:
    rng = random.Random(SEED)
    categorias = list(MODELOS)
    pesos = [0.26, 0.24, 0.20, 0.18, 0.12]
    canais = ["chat", "email", "telefone", "rede_social"]
    inicio = date(2026, 9, 1)
    destino = Path(__file__).resolve().parent.parent / "dados" / "reclamacoes.csv"

    with destino.open("w", newline="", encoding="utf-8") as arq:
        escritor = csv.writer(arq)
        escritor.writerow(["id", "data", "canal", "texto", "categoria_esperada"])
        for i in range(1, N + 1):
            categoria = rng.choices(categorias, weights=pesos)[0]
            texto = rng.choice(MODELOS[categoria])
            # 18% dos casos citam um segundo tema: ambiguidade proposital.
            if rng.random() < 0.18:
                outro = rng.choice([c for c in categorias if c != categoria])
                texto = f"{texto}, {MISTURA[outro]}"
            texto += rng.choice(URGENCIA)
            dia = inicio + timedelta(days=rng.randrange(90))
            escritor.writerow([i, dia.isoformat(), rng.choice(canais), texto, categoria])

    print(f"{N} reclamações sintéticas em {destino.name} (seed {SEED})")


if __name__ == "__main__":
    main()
