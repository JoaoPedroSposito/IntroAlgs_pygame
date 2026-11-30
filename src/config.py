#Configurações centrais do jogo (tela, objetos, painel, cores e caminhos).

# tela
LARGURA_TELA = 960
ALTURA_TELA = 640
FPS = 60
TITULO_JOGO = "Quem é a IA?"

# fontes
TAMANHO_FONTE_TITULO = 48
TAMANHO_FONTE_NOME = 30

# objetos
TEMPO_ESCANEAMENTO = 2
LADO_PARTICIPANTE = 100

# barra de nfluencia
BARRA_MAXIMO = 100
ATRASO_BARRA = (7.0, 10.0)
AUMENTO_ESCANEAMENTO = 12
AUMENTO_MENSAGEM_IA = 16
# visual barra 
BARRA_X = 260
BARRA_Y = 50
BARRA_LARGURA = 400
BARRA_ALTURA = 20
COR_BARRA = (255, 200, 0)
COR_FUNDO_BARRA = (60, 60, 80)

# dialogo
CAMINHO_DIALOGOS = "data/dialogos.json"
ATRASO_HUMANO = (3.5, 7.0)     
ATRASO_IA = (2, 4.5)         
DURACAO_BALAO = 7          
LARGURA_BALAO = 185 

LARGURA_ASSUNTO = 170       

# painel de pistas
PAINEL_X = 700
PAINEL_LARGURA = LARGURA_TELA - PAINEL_X
COR_PAINEL = (19, 34, 62)
TAMANHO_FONTE_PISTA = 25
ESPACO_LINHA = 24
INDENTACAO_PISTA = 25
MARGEM_ESQUERDA = 15
ESPACO_ENTRE_PARTICIPANTES = 10

# pistas
PISTAS_IA = [
    "Escreve com pontuação impecável.",
    "Quase nunca usa abreviações ou gírias.",
    "Responde logo depois de cada mensagem.",
    "Concorda com quase tudo que vê.",
    "Não reclama de nada.",  
    "Oferece ajuda e sugestões sem ninguém pedir.",
    "Fala com certeza, sempre.",
]
PISTAS_HUMANO = [
    "Usa gírias e abreviações.",
    "Conta o que aconteceu com ele.",
    "Reclama de alguma dificuldade do dia.",  
    "Demora um pouco para responder.",
    "Discorda ou briga com alguém.",
    "Escreve com cuidado, sem gírias.",
    "Admite que travou ou não sabe algo.",
]
PISTAS_NEUTRAS = [
    "Participa da conversa do começo ao fim.",
    "Já conversou com a turma em outros grupos.",
    "Fala de estudo e de trabalho.",
]

# balão de fala
COR_BALAO = (255, 255, 255)
COR_BORDA_BALAO = (212, 212, 212)    
COR_TEXTO_BALAO = (255,255,255)
ESPESSURA_BORDA_BALAO = 2
RAIO_CANTO_BALAO = 10                  
MARGEM_X_BALAO = 8                     
MARGEM_Y_BALAO = 6                     
DISTANCIA_BALAO = 10                 

# cores
BRANCO = (255, 255, 255)
PRETO = (0, 0, 0)
CINZA = (212, 212, 212)
AZUL_NOTURNO = (8, 14, 28)
COR_SUSPEITO = (220, 60, 60)

# arquivos
CAMINHO_SPRITES = "assets/imagens/spritesheet.bmp"

# sons
CAMINHO_MUSICA = "assets/sons/jogando.mp3"
CAMINHO_SOM_DERROTA = "assets/sons/derrota.mp3"
CAMINHO_SOM_VITORIA = "assets/sons/vitoria.mp3"
VOLUME_MUSICA = 0.5
VOLUME_MUSICA_JOGANDO = 0.2
VOLUME_SOM_DERROTA = 0.4
VOLUME_SOM_VITORIA = 0.8