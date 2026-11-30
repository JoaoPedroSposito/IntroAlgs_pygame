# Proposta Inicial do Jogo

## 1. Nome provisório do jogo

Quem é a IA?

## 2. Integrantes do grupo

- João Pedro Spósito Pereira Cézar
- Paulo Henrique Pereira De Souza 
- Saul de Castro Macedo


## 3. Tema escolhido

IA no Cotidiano e Uso Responsável, com o recorte "Conteúdos reais e artificiais".

 O jogo é sobre a dificuldade de separar o que foi escrito por uma pessoa do que foi gerado por uma IA. O jogador observa uma conversa de grupo em que um dos quatro participantes é uma IA e precisa decidir com base em pistas que não são provas. O tema aparece nas regras: escanear custa influência, e acusar errado é derrota. No fim, uma reflexão liga o resultado a uma ideia de uso responsável de IA.

## 4. Tipo de jogo

Jogo jogo de raciocínio, dedução (investigação), com leitura de diálogos, pistas e tempo.

## 5. Descrição geral do jogo

Na tela aparecem quatro participantes de um chat de grupo, cada um com avatar e balão de fala. Eles conversam sobre um assunto sorteado (um entre três diálogos). O jogador usa o mouse como lupa: ao colocar a lupa sobre um participante por alguns segundos, o painel lateral direito revela pistas sobre ele. Uma barra de influência no topo mostra o quanto a IA já dominou a conversa. O desafio é descobrir quem é a IA sem escanear demais e sem ser enganado por pistas ambíguas.
 

## 6. Objetivo do jogador

Identificar e acusar a IA antes que a barra de influência encha, e fazendo a maior pontuação que puder.

## 7. Regras principais

- Regra 1: um dos quatro participantes é a IA (sempre no papel A ou B do diálogo) e os outros três são pessoas.
- Regra 2: escanear um participante revela pistas e faz a barra de influência subir imediatamente.
- Regra 3: cada mensagem da IA também faz a barra subir, depois de um atraso (entre 7 e 10).
- Regra 4: clique esquerdo marca um suspeito e a tecla ESPAÇO acusa o marcado.
- Regra 5: a pontuação vale `int((100 - barra) * 10)` na vitória e 0 na derrota.

## 8. Condição de vitória

**Condição de vitória:**

Acusar a IA.

## 9. Condição de derrota ou encerramento

Acusar uma pessoa, ou deixar a barra de influência chegar ao máximo.
 
## 10. Elementos previstos no jogo

- **Personagem e elemento principal:** a lupa (mouse) e os quatro participantes do chat.
- **Obstáculos ou desafios:** pistas ambíguas, mensagens que enganam e a barra de influência que sobe.
- **Itens ou objetos de interação:** balões de fala, painel de pistas e marcação de suspeito.
- **Pontuação, vidas, tempo ou progresso:** barra de influência, pontuação final, tempo da barra e reflexão ao terminar a partida.

## 11. Controles previstos

ENTER inicia no menu, mouse sobre o participante escaneia, clique esquerdo marca suspeito, ESPAÇO acusa e ESC volta ao menu.

## 12. Principais dificuldades esperadas

- Dificuldade 1: sincronizar as mensagens com atrasos aleatórios e os balões na tela.
- Dificuldade 2: balancear a dificuldade (custo do escaneamento, aumento da barra e ambiguidade das pistas).
- Dificuldade 3: trabalhar em grupo no Git, com merges e conflitos entre as branches de cada integrante. 
- Dificuldade 4: Não era esperada, a contruibuição igualitária dos integrantes no repositório 

## 13. Escopo mínimo para a entrega final

 Menu, quatro participantes com balões de fala, sorteio da IA, lupa com escaneamento, painel de pistas, marcar e acusar, barra de influência, tela de vitória e derrota com pontuação e reflexão final, 3 diálogos, testes com pytest e README completo.

## 14. Possíveis melhorias, caso haja tempo

- Melhoria 1: reflexões ligadas às características de fala da pessoa acusada.
- Melhoria 2: pistas específicas por papel do diálogo, definidas no JSON.
- Melhoria 3: mais diálogos e assuntos, e ranking de pontuação.