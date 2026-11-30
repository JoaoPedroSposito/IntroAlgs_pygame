# Quem é a IA?

Projeto final da disciplina de Introdução a Algoritmos/Programação, desenvolvido com Python e Pygame.

## Integrantes do grupo

- João Pedro Spósito Pereira Cézar
- Paulo Henrique Pereira De Souza 
- Saul de Castro Macedo

## Estrutura do projeto

- `main.py`: ponto de entrada da aplicação.
- `src/`: código-fonte principal do jogo.
  - `config.py`: todas as constantes (tela, cores, tempos, caminhos, volumes).
  - `jogo.py`: função `executar_jogo` (estados, eventos e desenho).
  - `rodada.py`: sorteio da IA, distribuição das pistas e pontuação.
  - `dialogo.py`: classe `Dialogo` (ordem das falas, atrasos e balões).
  - `barra.py`: barra de influência.
  - `lupa.py`: escaneamento por tempo.
  - `participante.py`: avatar e estado de cada participante.
  - `reflexoes.py`: escolha da reflexão final.
  - `textos.py`: quebra de texto por largura.
  - `dados.py`: leitura dos arquivos JSON.
  - `sprites.py`: recorte dos avatares do spritesheet.
- `assets/`: imagens (`imagens/`) e sons (`sons/`).
- `data/`: `dialogos.json` (3 diálogos) e `reflexoes.json` (reflexões finais).
- `tests/`: testes unitários com `pytest`.
- `docs/`: documentação do projeto, incluindo a proposta.

## Descrição do jogo

Quatro participantes conversam em um chat. Três deles são pessoas e um é uma IA. O jogador observa a conversa, investiga os participantes com uma lupa para ver pistas e precisa descobrir quem é a IA antes que a influência dela sobre a conversa chegue a 100%.
 
As mensagens aparecem em balões sobre cada participante. Algumas pistas são ambíguas de propósito, então nenhuma delas entrega a resposta sozinha, a ideia é criar esse raciocício/reflexão, de que n podemos acusar nada com poucas informações. Existem 3 diálogos (Prova 3 de Computabilidade, Estágio em desenvolvimento e Trabalho de Filosofia) e um é sorteado a cada partida, o próximo sendo sempre difernete do atual.

## Objetivo do jogador

O objetivo é Identificar e acusar quem é a IA, antes que a barra de influência encha, fazendo a maior pontuação possível.

## Regras do jogo

- Cada participante tem pistas, reveladas ao escanear com a lupa (mouse parado sobre ele por alguns segundos).
- Escanear faz a barra de influência subir na hora.
- Cada mensagem da IA também faz a barra subir, depois de um atraso entre 7 e 10.
- Clique esquerdo do mouse em um participante deixa ele marcado como suspeito, e ESPAÇO acusa o participante marcado.
- Acusar a IA é vitória. Acusar uma pessoa ou deixar a barra encher é derrota.
- Pontuação na vitória: `int((100 - barra) * 10)`. Na derrota: 0.
- Ao final, o jogo mostra uma reflexão sobre uso responsável de IA de acordo com o resultado.
- O jogador começa com 1000 pontos e vai perdendo conforme a barra enche.
Os tempos, atrasos e o quanto a barra aumenta ficam em `src/config.py`.

## Controles

- ENTER: iniciar o jogo (menu)
- Mouse sobre o participante: investiga com a lupa
- Clique esquerdo: marcar suspeito
- Espaço: acusar o participante marcado
- ESC: voltar ao menu (jogando)

## Como executar o projeto

### 1. Clonar o repositório

```bash
git clone https://github.com/JoaoPedroSposito/IntroAlgs_pygame.git
cd IntroAlgs_pygame
pip install -r requirements.txt
python main.py
```

## Como executar os testes

```bash
python -m pytest
```

## Decisões técnicas

- Dados em JSON (`data/`), separados do código, para o Saul poder editar diálogos e reflexões sem mexer em Python.
- Constantes centralizadas em `src/config.py`, pra evitar números soltos no código.
- Lógica separada do desenho (sorteio, pontuação, barra, lupa e diálogo ficam em módulos testáveis sem abrir janela).
- Testes validam também os dados: os assuntos de `reflexoes.json` precisam ter o mesmo nome dos de `dialogos.json`.
- A música diminui o volume durante a partida pra melhorar a leitura das mensagens, e o mixer é protegido caso o computador não tenha saída de áudio.

## Créditos do que usamos
 
### Músicas e efeitos sonoros (Pixabay, licença Pixabay Content)
 
- `assets/sons/jogando.mp3`: "Investigation Piano", de leberch (https://pixabay.com/users/leberch-42823964/)
- `assets/sons/vitoria.mp3`: "Clean Logo Reveal", de Universfield (https://pixabay.com/users/universfield/)
- `assets/sons/derrota.mp3`: "Camera Flash", de MalarBrush (https://pixabay.com/users/malarbrush/)

### Imagens
 
- Sprites dos participantes, fundo do menu, tela final, lupa e balão de fala: geradas com o Gemini (Google), por João e Paulo.

### Fontes
 
- Consolas (fonte do sistema Windows). Em outros sistemas o jogo usa a fonte padrão do Pygame.
