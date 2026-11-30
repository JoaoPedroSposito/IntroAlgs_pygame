import pygame


from src.config import (
    LARGURA_TELA,
    ALTURA_TELA,
    FPS,
    TITULO_JOGO,
    LADO_PARTICIPANTE,
    BARRA_MAXIMO,
    AUMENTO_ESCANEAMENTO,
    BARRA_X,
    BARRA_Y,
    BARRA_LARGURA,
    BARRA_ALTURA,
    COR_BARRA,
    COR_FUNDO_BARRA,
    TAMANHO_FONTE_TITULO,
    TAMANHO_FONTE_NOME,
    CINZA,
    BRANCO,
    AZUL_NOTURNO,
    DURACAO_BALAO,
    LARGURA_BALAO,
    LARGURA_ASSUNTO,
    AUMENTO_MENSAGEM_IA,
    PAINEL_X,
    PAINEL_LARGURA,
    COR_PAINEL,
    COR_SUSPEITO,
    TAMANHO_FONTE_PISTA,
    ESPACO_LINHA,
    MARGEM_ESQUERDA,
    COR_TEXTO_BALAO,
    MARGEM_X_BALAO,
    MARGEM_Y_BALAO,
    DISTANCIA_BALAO,
    TAMANHO_FONTE_BALAO,
    ESPACO_LINHA_BALAO,
    CAMINHO_SPRITES,
    CAMINHO_MUSICA,
    VOLUME_MUSICA,
    VOLUME_MUSICA_JOGANDO,
    CAMINHO_SOM_DERROTA,
    VOLUME_SOM_DERROTA,
    CAMINHO_SOM_VITORIA,
    VOLUME_SOM_VITORIA
)
from src.participante import Participante
from src.lupa import Lupa
from src.rodada import preparar_rodada, calcular_pontos
from src.barra import BarraInfluencia
from src.textos import quebrar_texto
from src.dialogo import Dialogo
from src.sprites import pegar_sprite
from src.reflexoes import escolher_reflexao

def executar_jogo():
    """
    Abre a janela e roda o jogo até o jogador fechar.

    Informações relevantes:
        quatro estados: "menu", "jogando", "vitoria" e "derrota"
        Em cada volta do while (um frame) o jogo faz sempre 3 coisas:
        1) lê os eventos (teclado, fechar a janela)
        2) atualiza o que mudou (lupa, pistas)
        3) desenha tudo do zero e mostra na tela
    """
    pygame.init()
    som_vitoria = None
    som_derrota = None
    try:
        pygame.mixer.init()
        pygame.mixer.music.load(CAMINHO_MUSICA)
        pygame.mixer.music.set_volume(VOLUME_MUSICA)
        pygame.mixer.music.play(-1)
        som_derrota = pygame.mixer.Sound(CAMINHO_SOM_DERROTA)
        som_vitoria =  pygame.mixer.Sound(CAMINHO_SOM_VITORIA)
        som_derrota.set_volume(VOLUME_SOM_DERROTA)
        som_vitoria.set_volume(VOLUME_SOM_VITORIA)
    except pygame.error:
        pass   

    tela = pygame.display.set_mode((LARGURA_TELA,ALTURA_TELA))
    pygame.display.set_caption(TITULO_JOGO)

    # as fontes são criadas UMA vez aqui, fora do loop, e só depois do pygame.init()
    fonte_titulo = pygame.font.Font(None, TAMANHO_FONTE_TITULO)
    fonte_nome = pygame.font.Font(None, TAMANHO_FONTE_NOME)
    fonte_pista = pygame.font.Font(None, TAMANHO_FONTE_PISTA)
    fonte_balao = pygame.font.Font(None, TAMANHO_FONTE_BALAO)
    fonte_menu = pygame.font.SysFont("consolas", 64, bold=True)
    fonte_end = pygame.font.SysFont("consolas", 50, bold=True)
    fonte_instrucao = pygame.font.SysFont("consolas", 22)
    fonte_pontos_end = pygame.font.SysFont("consolas", 50)
    titulo_menu = fonte_menu.render(TITULO_JOGO, True, (99, 235, 255))
    instrucao_menu = fonte_instrucao.render("Pressione Enter Para Jogar", True, (195, 215, 230))
    pos_titulo = titulo_menu.get_rect(center=(LARGURA_TELA // 2, 220))
    pos_instrucao = instrucao_menu.get_rect(center=(LARGURA_TELA // 2, 275))
    # balões de fala (imagem do João)
    balao_fala = pygame.image.load("assets/imagens/sprite_balaozinho_de_fala.png").convert_alpha()
    balao_esquerda = balao_fala.subsurface((110,138,1122,428))  # recorta só o balão da imagem, sem a margem em volta
    # a ponta da arte aponta para a esquerda; espelha para a coluna da direita
    balao_direita = pygame.transform.flip(balao_esquerda,True,False)  

    fundo_menu = pygame.image.load("assets/imagens/menu.png").convert()
    fundo_menu = pygame.transform.scale(fundo_menu, tela.get_size())
    fundo_end = pygame.image.load("assets/imagens/end.png").convert()
    fundo_end = pygame.transform.scale(fundo_end, tela.get_size())
    lupa_normal = pygame.transform.scale(pygame.image.load("assets/imagens/sprite_lupa_normal.png").convert_alpha(), (80, 80))
    lupa_ativa = pygame.transform.scale(pygame.image.load("assets/imagens/sprite_lupa_variada.png").convert_alpha(), (80, 80))

    

    relogio = pygame.time.Clock()
    rodando = True

    # os 4 participantes: (nome, x do centro, y do centro, cor RGB)
    participantes = [
        Participante("João", 100, 230, (90, 160, 250)),
        Participante("Paulo", 600, 230, (255, 150, 90)),
        Participante("Saul", 100, 460, (120, 200, 130)),
        Participante("Tiago", 600, 460, (230,  110, 170)),            
    ] 

    posicoes_x = [81,750,1417,2084]   # onde cada rosto começa na folha de sprites (X de cada um; Y e tamanho são comuns)
    topo_rosto = 434
    lado_recorte = 598
    for i,participante in enumerate(participantes):
        participante.imagem = pegar_sprite(CAMINHO_SPRITES,posicoes_x[i],topo_rosto,lado_recorte,lado_recorte,LADO_PARTICIPANTE/lado_recorte)

    estado = "menu"
    suspeito = None
    barra = BarraInfluencia()
    lupa = Lupa()
    dialogo = Dialogo()
    pontos = 0
    reflexao = ""

    while rodando:

        # O dt faz o tempo ser o mesmo em qualquer computador
        tempo_decorrido = relogio.tick(FPS) / 1000
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                rodando = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN and estado == "menu":
                    # começa a rodada: sorteia a IA e distribui as pistas
                    preparar_rodada(participantes)
                    dialogo.iniciar(participantes)
                    suspeito = None
                    barra = BarraInfluencia()
                    estado = "jogando"
                elif event.key == pygame.K_RETURN and estado in ("vitoria", "derrota"):
                    estado = "menu"
                elif event.key == pygame.K_SPACE and estado == "jogando" and suspeito is not None:
                    pontos = calcular_pontos(barra.valor_atual, suspeito.eh_ia)
                    if suspeito.eh_ia:
                        estado = "vitoria"
                        reflexao = escolher_reflexao("acertou", dialogo.assunto)
                        if som_vitoria is not None:
                            som_vitoria.play()
                    else:
                        estado = "derrota"
                        reflexao = escolher_reflexao("acusou_humano")
                        if som_derrota is not None:
                            som_derrota.play()
                elif event.key == pygame.K_ESCAPE:
                    # ESC volta ao menu; no menu, ele fecha o jogo
                    if estado == "jogando":
                        estado = "menu"
                    elif estado == "menu":
                        rodando = False
            # Marcação de suspeito 
            elif event.type == pygame.MOUSEBUTTONDOWN and estado == "jogando":
                if event.button == 1:
                    for participante in participantes:
                        if participante.esta_sob(event.pos):
                            if participante is suspeito:
                                suspeito = None
                            else:
                                suspeito = participante

        pygame.mouse.set_visible(estado != "jogando")  # na partida o cursor some, porque a lupa faz esse papel
        # posição atual do mouse: (x, y) 
        # lembrem de usar a variavel e n get_pos() toda hora
        local_mouse = pygame.mouse.get_pos()  
        tela.fill(AZUL_NOTURNO)

        if pygame.mixer.get_init():
            if estado == "jogando":
                pygame.mixer.music.set_volume(VOLUME_MUSICA_JOGANDO)
            else:
                pygame.mixer.music.set_volume(VOLUME_MUSICA)

        if estado == "menu":
            tela.blit(fundo_menu, (0, 0))
            tela.blit(titulo_menu, pos_titulo)
            if pygame.time.get_ticks() % 1000 < 700:  # pisca: aparece 700 ms a cada 1000
                tela.blit(instrucao_menu, pos_instrucao)
    
            # uma Lupa nova a cada frame no menu: zera o escaneamento ao voltar
            lupa = Lupa()
        elif estado == "jogando":
            # sob_lupa guarda quem está com o mouse em cima neste frame
            sob_lupa = None
            for participante in participantes:
                participante.desenhar(tela, fonte_nome)
                if participante is suspeito:
                    pygame.draw.rect(tela, COR_SUSPEITO, participante.rect.inflate(5, 5), 3)
                    surface = fonte_nome.render("SUSPEITO", True, COR_SUSPEITO)
                    retangulo = surface.get_rect(center=(participante.rect.centerx, participante.rect.bottom + 20))
                    tela.blit(surface, retangulo)
                if participante.esta_sob(local_mouse):
                    # inflate(10, 10) devolve uma cópia do quadrado 10 pixels maior (5 de cada lado)
                    # maior (6 de cada lado); o 3 é a espessura da linha
                    pygame.draw.rect(tela, BRANCO, participante.rect.inflate(10, 10), 3)    
                    sob_lupa = participante
            pontos_possiveis = calcular_pontos(barra.valor_atual, True)   # quanto o jogador ganharia se acusasse a IA agora (True = acertou)
            pontuacao = fonte_titulo.render("Pontos: " + str(pontos_possiveis), True, BRANCO)
            retangulo = pontuacao.get_rect(topright=(910, 40))
            tela.blit(pontuacao, retangulo)
            # atualizar devolve True no frame em que o escaneamento completa
            # aí a pista do participante escaneado é revelada
            if lupa.atualizar(sob_lupa, tempo_decorrido):
                if lupa.escaneando.revelar_pista():
                    barra.subir_escaneamento(AUMENTO_ESCANEAMENTO)

            # mostra a progressão da identificação da pista
            if sob_lupa is not None and sob_lupa.pistas_disponiveis:  # só mostra a barra se ainda há pista para revelar
                retrato = sob_lupa.rect
                progresso = lupa.progresso / lupa.tempo_escaneamento  # fração do escaneamento já feita (0 a 1)
                largura_cheia = int(retrato.width*progresso)
                trilho = pygame.Rect(retrato.left, retrato.bottom + 5, retrato.width, 4)
                pygame.draw.rect(tela,(55,84,110),trilho)
                if largura_cheia > 0:
                    preenchimento = (trilho.x,trilho.y, largura_cheia,trilho.height)
                    pygame.draw.rect(tela,(99,235,255), preenchimento)
            barra.atualizar(tempo_decorrido)

            fala = dialogo.atualizar(tempo_decorrido)
            if fala is not None:
                participante, texto = fala
                participante.mensagem_atual = texto
                participante.tempo_balao = DURACAO_BALAO
                if participante.eh_ia:
                    barra.subir(AUMENTO_MENSAGEM_IA)     # sobe com atraso: é o delay combinado

            if barra.encheu():
                estado = "derrota"
                pontos = 0
                reflexao = escolher_reflexao("barra_cheia")
                if som_derrota is not None:
                    som_derrota.play()
                        # Painel de pistas
            painel = pygame.Rect(PAINEL_X, 100, PAINEL_LARGURA, ALTURA_TELA - 100)
            cor_borda = (55, 84, 110)
            cor_ciano = (99, 235, 255)

            pygame.draw.rect(tela, COR_PAINEL, painel)
            pygame.draw.rect(tela, cor_borda, painel, 1)

            texto_x = painel.left + MARGEM_ESQUERDA
            largura_util = painel.width - 2 * MARGEM_ESQUERDA
            titulo = fonte_nome.render("Pistas coletadas", True, cor_ciano)
            tela.blit(titulo, (texto_x, painel.top + 12))

            linha_y = painel.top + 52
            painel_vazio = True

            for participante in participantes:
                if participante.pistas_reveladas:
                    painel_vazio = False
                    pygame.draw.line(tela, cor_borda,(texto_x, linha_y - 5),(texto_x + largura_util, linha_y - 5))

                    nome = fonte_nome.render(participante.nome, True, BRANCO)
                    tela.blit(nome, (texto_x, linha_y))
                    linha_y += ESPACO_LINHA

                    for pista in participante.pistas_reveladas:
                        linhas = quebrar_texto("- " + pista, fonte_pista, largura_util)
                        for linha in linhas:
                            texto = fonte_pista.render(linha, True, CINZA)
                            tela.blit(texto, (texto_x, linha_y))
                            linha_y += ESPACO_LINHA

                    linha_y += 10

            if painel_vazio:
                dica = "Mantenha a lupa sobre um participante para revelar uma pista."
                for linha in quebrar_texto(dica, fonte_pista, largura_util):
                    texto = fonte_pista.render(linha, True, CINZA)
                    tela.blit(texto, (texto_x, linha_y))
                    linha_y += ESPACO_LINHA

            # barra de influência
            pygame.draw.rect(tela, COR_FUNDO_BARRA, (BARRA_X, BARRA_Y, BARRA_LARGURA, BARRA_ALTURA))
            largura_cheia = int(BARRA_LARGURA * barra.valor_atual / BARRA_MAXIMO)
            pygame.draw.rect(tela, COR_BARRA, (BARRA_X, BARRA_Y, largura_cheia, BARRA_ALTURA))
            texto = fonte_nome.render("INFLUÊNCIA DA IA: " + str(int(barra.valor_atual)) + "%", True, BRANCO)
            tela.blit(texto, (BARRA_X, BARRA_Y - 28))

            # \u00a0 é um espaço que não quebra linha: mantém o "de" colado na palavra seguinte
            texto_assunto = ("Assunto: " + dialogo.assunto).replace(" de ", " de\u00a0")
            linhas_assunto = quebrar_texto(texto_assunto, fonte_nome, LARGURA_ASSUNTO)
            assunto_eixo_y = 20
            for linha in linhas_assunto:
                surface = fonte_nome.render(linha, True, BRANCO)
                tela.blit(surface, (20, assunto_eixo_y))
                assunto_eixo_y += ESPACO_LINHA

            # Balões
            for participante in participantes:
                if participante.tempo_balao > 0:
                    participante.tempo_balao -= tempo_decorrido
                    # espaço da ponta do balão, onde o texto não pode ficar
                    margem_ponta = 16
                    largura_texto = LARGURA_BALAO -2 *MARGEM_X_BALAO - margem_ponta
                    linhas = quebrar_texto(participante.mensagem_atual, fonte_balao, largura_texto)
                    altura = len(linhas)*ESPACO_LINHA_BALAO + 2* MARGEM_Y_BALAO
                    # coluna da esquerda: balão abre para a direita; coluna da direita: abre para a esquerda
                    if participante.rect.centerx < LARGURA_TELA//2:
                        sprite_balao = balao_esquerda
                        balao_x = participante.rect.right + DISTANCIA_BALAO
                        texto_x = balao_x + margem_ponta + MARGEM_X_BALAO
                    else:
                        sprite_balao = balao_direita
                        balao_x = participante.rect.left - DISTANCIA_BALAO - LARGURA_BALAO
                        texto_x = balao_x + MARGEM_X_BALAO
                    balao_y = participante.rect.top
                     # estica o balão para a altura exata das linhas 
                    imagem_balao = pygame.transform.scale(sprite_balao,(LARGURA_BALAO,altura))   
                    tela.blit(imagem_balao,(balao_x,balao_y)) 
                    texto_y = balao_y + MARGEM_Y_BALAO 
                    for linha in linhas:
                        surface = fonte_balao.render(linha, True, COR_TEXTO_BALAO)
                        tela.blit(surface,(texto_x,texto_y))
                        texto_y += ESPACO_LINHA_BALAO
                

            #Lupa
            # desenhada por último para ficar por cima de tudo
            imagem_lupa = lupa_ativa if sob_lupa is not None else lupa_normal
            tela.blit(imagem_lupa, (local_mouse[0] - 25, local_mouse[1] - 25))

        elif estado == "vitoria" or estado == "derrota":
            if estado == "vitoria":
                tela.blit(fundo_end, (0,0))
                mensagem = "Você encontrou a IA!"
            else:
                tela.blit(fundo_end, (0,0))
                mensagem = "Você deixou a IA dominar"
                
            titulo_end = fonte_end.render(mensagem, True, (99, 235, 255))
            retangulo = titulo_end.get_rect(center=(LARGURA_TELA // 2, 70))
            tela.blit(titulo_end, retangulo)
            pontuacao = fonte_pontos_end.render("Pontuação: " + str(pontos), True, (195, 215, 230))
            retangulo = pontuacao.get_rect(center=(LARGURA_TELA // 2, 145))
            tela.blit(pontuacao, retangulo)

            linhas_reflexao = quebrar_texto(reflexao, fonte_pista, 230)
            reflexao_eixo_y = 310
            for linha in linhas_reflexao:
                surface = fonte_pista.render(linha, True, BRANCO)
                retangulo = surface.get_rect(centerx=LARGURA_TELA // 2, top=reflexao_eixo_y)
                tela.blit(surface, retangulo)
                reflexao_eixo_y += ESPACO_LINHA
        # mostra na janela o que foi desenhado neste frame
        pygame.display.flip()

    pygame.quit()