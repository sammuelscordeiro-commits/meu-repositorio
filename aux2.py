from PPlay.window import *
from PPlay.sprite import *
from PPlay.keyboard import*
from PPlay.sprite import *

def inicializar_player():
    # Carrega os 3 arquivos separados na memória
    player_frames = [
        Sprite("meu_personagem1.png"), 
        Sprite("meu_personagem2.png"),
        Sprite("meu_personagem3.png")
    ]
    
    # Coloca todos na posição inicial do mapa
    for frame in player_frames:
        frame.x = 200
        frame.y = 100

    # VARIÁVEIS DE CONTROLE DA ANIMAÇÃO (Criadas uma vez só aqui!)
    frame_atual = 1      # Começa no frame estático
    cronometro = 0       # Zera o relógio do jogo
    tempo_frame = 0.15   # Cada frame dura 0.15 segundos na tela


def controlar_player(player_frames, frame_atual, cronometro, tempo_frame, teclado, janela):
    dt = janela.delta_time()
    velocidade = 300

    if teclado.key_pressed("DOWN") or teclado.key_pressed("S"):
        # Move todos os frames juntos para manter a posição alinhada
        for frame in player_frames:
            frame.y += velocidade * dt
            
        # Avança o relógio com o tempo real que passou (dt)
        cronometro += dt
        if cronometro >= tempo_frame:
            cronometro = 0 # Reseta o relógio
            # Alterna os índices: 0 -> 1 -> 2 -> 0 -> 1...
            frame_atual = (frame_atual + 1) % len(player_frames)
    else:
        # Quando solta a tecla, força o boneco a ficar parado no frame neutro
        frame_atual = 1
        cronometro = 0

player_frames, frame_atual, cronometro, tempo_frame = inicializar_player()
janela = Window(800, 600)
janela.set_title("Get Runner - Mapa Pro")
teclado = janela.get_keyboard()

chao = Sprite("nchao.png") 
# personagem = Sprite("meu_personagem1.png")

# personagem.width = 100
# personagem.height = 100
# personagem.x = (janela.width / 2) - (personagem.width / 2)
# # personagem.y = janela.height - personagem.height - 50

while True:
    janela.set_background_color((0,0,0))
    # for i in range(0, int(janela.width // chao.width) + 1):
    #     for j in range(0, int(janela.height // chao.height) + 1):
    #         chao.x = i * chao.width
    #         chao.y = j * chao.height
    # 2. Controla o player passando as variáveis e recebendo os novos valores de volta
    frame_atual, cronometro = controlar_player(
        player_frames, frame_atual, cronometro, tempo_frame, teclado, janela
    )

    # 3. Desenha APENAS o frame que está ativo no momento
    chao.draw()
    player_frames[frame_atual].draw()    
    janela.update()