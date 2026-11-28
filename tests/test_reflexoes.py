from src.config import CAMINHO_DIALOGOS
from src.dados import carregar_json
from src.reflexoes import escolher_reflexao, CAMINHO_REFLEXOES


def test_arquivo_tem_os_3_tipos_com_3_frases():
    """Confere os 3 tipos, com 3 frases de texto em cada lista."""
    reflexoes = carregar_json(CAMINHO_REFLEXOES)
    assert sorted(reflexoes.keys()) == ["acertou", "acusou_humano", "barra_cheia"]
    listas = [reflexoes["acusou_humano"], reflexoes["barra_cheia"]]
    listas += list(reflexoes["acertou"].values())
    for frases in listas:
        assert len(frases) == 3
        assert all(isinstance(frase, str) and frase != "" for frase in frases)


def test_todo_assunto_dos_dialogos_tem_reflexao_de_acerto():
    """Cada assunto do dialogos.json precisa ter 3 frases em "acertou"."""
    reflexoes = carregar_json(CAMINHO_REFLEXOES)
    for dialogo in carregar_json(CAMINHO_DIALOGOS):
        assert dialogo["assunto"] in reflexoes["acertou"]


def test_escolher_reflexao_devolve_frase_do_tipo():
    """Em "acusou_humano" e "barra_cheia", a frase vem da lista do tipo."""
    reflexoes = carregar_json(CAMINHO_REFLEXOES)
    for tipo in ["acusou_humano", "barra_cheia"]:
        for _ in range(20):
            assert escolher_reflexao(tipo) in reflexoes[tipo]


def test_acertou_usa_as_frases_do_assunto():
    """Em "acertou", a frase vem da lista do assunto pedido."""
    reflexoes = carregar_json(CAMINHO_REFLEXOES)
    for assunto, frases in reflexoes["acertou"].items():
        for _ in range(20):
            assert escolher_reflexao("acertou", assunto) in frases


def test_acertou_sem_assunto_conhecido_usa_o_geral():
    """Assunto novo ou ausente cai nas frases gerais, sem dar erro."""
    reflexoes = carregar_json(CAMINHO_REFLEXOES)
    for assunto in [None, "Assunto que não existe"]:
        for _ in range(20):
            assert escolher_reflexao("acertou", assunto) in reflexoes["acertou"]["geral"]
