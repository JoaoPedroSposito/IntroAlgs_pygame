import random

from src.dados import carregar_json

CAMINHO_REFLEXOES = "data/reflexoes.json"

def escolher_reflexao(tipo, assunto=None):
    """Devolve uma frase sorteada do tipo pedido (em "acertou", usa o assunto da rodada)."""
    frases = carregar_json(CAMINHO_REFLEXOES)[tipo]
    if tipo == "acertou":
        if assunto in frases:
            frases = frases[assunto]
        else:
            frases = frases["geral"]
    return random.choice(frases)

