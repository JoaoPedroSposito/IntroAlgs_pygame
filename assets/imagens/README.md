# Imagens de Quem é a IA?

Esta pasta reúne os fundos de tela, os retratos dos quatro participantes, as duas versões da lupa e o balão usado nas conversas.

## Arquivos

| Imagem | Onde aparece |
| --- | --- |
| [menu.png](menu.png) | Fundo do menu inicial. O jogo desenha o título e a instrução para pressionar Enter sobre a imagem. |
| [end.png](end.png) | Fundo das telas de vitória e derrota. A mensagem exibida depende do resultado da partida. |
| [spritesheet.bmp](spritesheet.bmp) | Folha de sprites com os retratos de João, Paulo, Saul e Tiago. |
| [sprite_lupa_normal.png](sprite_lupa_normal.png) | Cursor durante a investigação, enquanto o mouse está fora dos retratos. |
| [sprite_lupa_variada.png](sprite_lupa_variada.png) | Versão ativa da lupa, exibida quando o mouse passa sobre o retrato de um participante. |
| [sprite_balaozinho_de_fala.png](sprite_balaozinho_de_fala.png) | Balão que exibe a fala de cada participante. A ponta indica quem está falando. |

## Recortes dos retratos

O jogo recorta cada rosto da folha `spritesheet.bmp` e o exibe em 100 × 100 pixels. As coordenadas X e Y indicam onde começa cada recorte, contando a partir do canto superior esquerdo da folha.

| Participante | X | Y | Tamanho do recorte |
| --- | ---: | ---: | --- |
| João | 76 | 57 | 258 × 258 px |
| Paulo | 388 | 57 | 258 × 258 px |
| Saul | 699 | 57 | 258 × 258 px |
| Tiago | 1011 | 57 | 258 × 258 px |

## Como substituir as imagens

- **Fundos.** A janela do jogo mede 960 × 640 pixels. Use a proporção 3:2 e deixe espaço para os textos que o jogo desenha sobre cada fundo.
- **Retratos.** Mantenha cada rosto dentro do recorte indicado na tabela. Se mudar a posição dos rostos na folha, atualize as coordenadas em [jogo.py](../../src/jogo.py).
- **Lupas.** As duas versões são exibidas em 80 × 80 pixels. Preserve a transparência do PNG e mantenha a lente na mesma posição nas duas imagens para que o cursor não pareça saltar quando muda de estado.
- **Balão.** O jogo usa um recorte de 1122 × 428 pixels que começa em X = 110 e Y = 138. A ponta da arte original aponta para a esquerda. Para os participantes da direita, o jogo espelha o balão horizontalmente. A altura é ajustada ao número de linhas da fala.