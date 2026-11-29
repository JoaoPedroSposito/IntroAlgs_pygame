import random

from src.dados import carregar_json
from src.config import CAMINHO_DIALOGOS, ATRASO_HUMANO, ATRASO_IA


class Dialogo:
    """
    Controla a conversa do chat: quem fala, o que fala e quando.

    Atributos:
        dialogos (list): todos os diálogos lidos do JSON
        assunto (str): assunto do diálogo sorteado
        ordem (list): ordem dos papéis falando, por exemplo ["A", "B", ...]
        falas (dict): papel -> lista de falas (já na versão humana ou de IA)
        participantes (dict): papel -> Participante que representa esse papel
        usadas (dict): papel -> quantas falas desse papel já foram ditas
        indice (int): posição atual dentro de "ordem"
        espera (float): segundos que faltam para a próxima fala
    """

    def __init__(self):
        self.dialogos = carregar_json(CAMINHO_DIALOGOS) 
        self.anterior = None
        self.assunto = ""
        self.ordem = []  # ordem de fala dos papeis
        self.falas = {}
        self.participantes = {}   # participante que representa o papel
        self.usadas = {}
        self.indice = 0     # posição na ordem de fala
        self.espera = 0

    def sortear_espera(self):
        """Sorteia quanto tempo falta para a próxima fala, conforme quem vai falar."""
        papel = self.ordem[self.indice]
        if self.participantes[papel].eh_ia:
            return random.uniform(ATRASO_IA[0], ATRASO_IA[1])  # uniform sorteia 
        return random.uniform(ATRASO_HUMANO[0], ATRASO_HUMANO[1])

    def iniciar(self, participantes):
        """
        Começa um diálogo novo.

        Parâmetros:
            participantes (list): os 4 Participante, um deles já marcado como IA
        """
        # escolhe um diálogo diferente do anterior
        opcoes = [dialogo for dialogo in self.dialogos if dialogo is not self.anterior]
        if len(opcoes) == 0:
            opcoes = self.dialogos
        escolhido = random.choice(opcoes)  
        self.anterior = escolhido

        self.assunto = escolhido["assunto"]
        self.ordem = escolhido["ordem"]

        ia = [participante for participante in participantes if participante.eh_ia][0]
        humanos = [participante for participante in participantes if not participante.eh_ia]
        random.shuffle(humanos)
        papel_ia = random.choice(["A", "B"])

        self.participantes = {}
        self.falas = {}
        self.usadas = {}
        for papel in ["A", "B", "C", "D"]:
            if papel == papel_ia:
                self.participantes[papel] = ia
                versao = "ia"
            else:
                self.participantes[papel] = humanos.pop()
                versao = "humano"
            self.falas[papel] = escolhido["papeis"][papel][versao]
            self.usadas[papel] = 0

        self.indice = 0
        self.espera = self.sortear_espera()

    def atualizar(self, tempo_decorrido):
        """
        Faz o tempo passar.

        Parâmetros:
            tempo_decorrido (float): segundos desde o frame anterior (dt)
        """
        if self.indice >= len(self.ordem):
            return None                       # o diálogo acabou
        self.espera -= tempo_decorrido
        if self.espera > 0:
            return None                                   

        papel = self.ordem[self.indice]              
        texto = self.falas[papel][self.usadas[papel]]   # quantas falas foram ditas, de daquele papel, e pega a próxima
        participante = self.participantes[papel]
        self.usadas[papel] += 1
        self.indice += 1
        if self.indice < len(self.ordem):
            self.espera = self.sortear_espera()    # se ainda tiver fala soeteia o tempo
        return participante, texto