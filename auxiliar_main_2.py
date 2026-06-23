from PPlay.window import *
from PPlay.mouse import *
from PPlay.animation import * 
from PPlay.sprite import *
from player import *
from mapa001 import *
from buguizinho import *
# --- IMPORTA O SEU NOVO MÓDULO ---
from corredor1 import *
# --- INICIALIZAÇÕES DO JOGO ---
janela = Window(800, 600)
mouse = Mouse()
teclado = janela.get_keyboard()

# Definição dos Estados do Jogo (Incluindo o Estado Morrendo)
menu, trovao, corredor, jogando, pausado, game_over, corredor2, fase2, corredor3, fase3, vitoria, morrendo = 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12
sprite_pause = Sprite("pause.png")
sprite_pause.x = janela.width - sprite_pause.width - 15  # 15 pixels de folga da borda direita
sprite_pause.y = 15

sprite_morte = Sprite("morte.png", 6)
sprite_morte.set_total_duration(0.8)

# Corações ou Barra de Vida (ajuste o caminho do arquivo se necessário)
# Se a sua imagem tem 3 frames na horizontal, passamos 3 colunas e 1 linha:
hud_vida = Sprite("vida_player.png", 3) 
vida_atual = 3 # 3 significa vida cheia (Frame 0)

# Variáveis de controle do jogador
vida_atual = 3       # Começa com 3 vidas/corações
invencivel = False   # Se True, o player não toma dano
tempo_invencivel = 0 # Cronômetro para o piscar
situacao_jogo = menu
tempo_trovao = 0.0

# Botão do Menu
jogar_botao = Sprite("bot_jog.png")
jogar_botao.x = janela.width/2 - jogar_botao.width/2
jogar_botao.y = janela.height/2 - jogar_botao.height/2

# Inicializa o Player, Monstros e os Sprites de Ataque (10 frames)
# --- ADICIONE ISSO NO TOPO DA SUA MAIN ---
# --- SUAS VARIÁVEIS DE ANTES ---
vida_maxima_dos_bugs = 2  
velocidade_bug, lista_bugs = inicializar_bug()

# --- ADICIONE ESSA VARIÁVEL EXATAMENTE AQUI ---
ondas_limpas = 0  # Conta quantas vezes os monstros foram reinicializados!
animacao_y, animacao_x, player_atual, player_x, player_y, velocidade = inicializar_player()
ataque_x, ataque_y = inicializar_ataque()

# VARIÁVEL DO MAPA ATUAL:
# O jogo começa no Menu, então a lista de paredes começa vazia.
# Ela será preenchida dinamicamente nas trocas de estados dentro do while True!
lista_paredes = []


# =======================================================
# LOOP PRINCIPAL DO JOGO (DENTRO DA MAIN CORRIGIDA)
# =======================================================
while True:
    dt = janela.delta_time()

    # ---------------------------------------------------
    # ESTADO 1: MENU
    # ---------------------------------------------------
    if situacao_jogo == menu:
        janela.set_background_color((0,0,0))
        jogar_botao.draw()

        if mouse.is_button_pressed(1):
            if mouse.is_over_object(jogar_botao):
                janela.delay(150) # Evita cliques fantasmas
                situacao_jogo = trovao 
                tempo_trovao = 0.0

    # ---------------------------------------------------
    # ESTADO 2: TROVÃO
    # ---------------------------------------------------
    elif situacao_jogo == trovao:
        tempo_trovao = rodar_trovao(dt, tempo_trovao,janela)
        
        if tempo_trovao >= 1.5: 
            situacao_jogo = corredor # Avança para o corredor
            
            animacao_y, animacao_x, player_atual, player_x, player_y, velocidade = inicializar_player()
            player_x = 60   
            player_y = 275  

            lista_paredes = list(inicializar_corredor_visual())

    # ---------------------------------------------------
    # ESTADO 3: CORREDOR
    # ---------------------------------------------------
    elif situacao_jogo == corredor: 
        janela.set_background_color((0,110,0)) 
        
        desenhar_mapa(lista_paredes, [])
        
        # Agora estamos recebendo os 8 valores que a função devolve
        animacao_y, animacao_x, player_atual, player_x, player_y, velocidade, invencivel, tempo_invencivel = rodar_corredor(
            dt, janela, teclado, mover_player, desenhar_mapa, animacao_y, animacao_x, ataque_x, ataque_y, player_atual, player_x, player_y, velocidade, lista_paredes
        )
        
        # O restante do código permanece igual
        player_atual.x = player_x
        player_atual.y = player_y
        player_atual.draw()
        
        if player_x >= 730:
            situacao_jogo = jogando
            player_x = 375  
            player_y = 55   
            lista_paredes = list(inicializar_mapa1())

            bloco_tranca_porta = Sprite("borda_bai.png") 
            bloco_tranca_porta.x = 375 
            bloco_tranca_porta.y = 560 
            lista_paredes.append(bloco_tranca_porta)

            ondas_limpas = 0
            tempo_no_chao = 0.0 

    # ---------------------------------------------------
    # ESTADO 4: JOGANDO (FASE 1)
    # ---------------------------------------------------
    elif situacao_jogo == jogando:
        janela.set_background_color((0, 110, 0))
        
        if teclado.key_pressed("ESCAPE") or teclado.key_pressed("P"):
            situacao_jogo = pausado
        if mouse.is_button_pressed(1) and mouse.is_over_object(sprite_pause):
            janela.delay(150) 
            situacao_jogo = pausado

        # Agora o player recebe e trata a invencibilidade corretamente
        animacao_y, animacao_x, player_atual, player_x, player_y, velocidade, invencivel, tempo_invencivel = mover_player(
            dt, janela, teclado, animacao_y, animacao_x, ataque_x, ataque_y, player_atual, player_x, player_y, velocidade, lista_paredes, invencivel, tempo_invencivel
        )
        
        # Corrigido: Usamos a variável global 'atacando' do escopo interno através do gerenciar_combate
        # Retiramos a checagem manual que sobrescrevia a trava do espaço do player.py
        
        desenhar_mapa(lista_paredes, [])
        
        # Corrigido o bug de digitação: trocado 'velocidad_bug' por 'velocidade_bug'
        lista_bugs = mover_bug(dt, lista_bugs, player_x, player_y, velocidade_bug)
        
        # Processa o combate e computa os stuns/danos
        # Passamos a variável global 'atacando' importada do módulo do player
        import player
        atacando_atual = player.atacando
        
        atacando_retorno, vida_atual, invencivel = gerenciar_combate_bugs(
            lista_bugs, player_x, player_y, player_atual, ataque_x, ataque_y, 
            atacando_atual, invencivel, tempo_invencivel, vida_atual
        )
        player.atacando = atacando_retorno # Devolve o estado do ataque pro módulo do player
        
        if invencivel:
            tempo_invencivel += dt 
            if tempo_invencivel >= 1.5: 
                invencivel = False      
                tempo_invencivel = 0.0  
        
        if vida_atual <= 0:
            situacao_jogo = morrendo
            sprite_morte.set_curr_frame(0)
            tempo_no_chao = 0.0 

        if len(lista_bugs) == 0:
            ondas_limpas += 1  
            if ondas_limpas < 3:
                velocidade_bug += 20
                _, lista_bugs = inicializar_bug()
                for m in lista_bugs:
                    m["vida"] = 2 + ondas_limpas 
                print(f"[ALERTA] Onda {ondas_limpas} limpa! Próxima vindo...")
            elif ondas_limpas == 3:
                if 'bloco_tranca_porta' in locals() and bloco_tranca_porta in lista_paredes:
                    lista_paredes.remove(bloco_tranca_porta)
                print("[PORTA ABERTA] 3 ondas limpas! Porta de baixo liberada!")

        if player_y >= 550 and ondas_limpas >= 3:
            situacao_jogo = corredor2  
            janela.delay(150)
            animacao_y, animacao_x, player_atual, player_x, player_y, velocidade = inicializar_player()
            player_x = 60   
            player_y = 275  
            lista_paredes = list(inicializar_corredor2_visual())

        for m in lista_bugs:
            if not m["stunado"] or (int(m["tempo_stun"] / 0.1) % 2 == 0):
                m["atual"].draw()

        player_atual.x = player_x
        player_atual.y = player_y
        if not invencivel or (int(tempo_invencivel / 0.1) % 2 == 0):
            player_atual.draw()

        hud_vida.x = 15
        hud_vida.y = 15
        if vida_atual == 3: hud_vida.set_curr_frame(0)
        elif vida_atual == 2: hud_vida.set_curr_frame(1)
        elif vida_atual >= 1: hud_vida.set_curr_frame(2)
        hud_vida.draw()
        
        sprite_pause.draw()
    # ---------------------------------------------------
    # ESTADO 5: PAUSADO
    # ---------------------------------------------------
    elif situacao_jogo == pausado:
        desenhar_mapa(lista_paredes, [])
        for m in lista_bugs:
            m["atual"].draw()
        player_atual.draw()
        hud_vida.draw()
        sprite_pause.draw() 
        
        if mouse.is_button_pressed(1) and mouse.is_over_object(sprite_pause):
            janela.delay(150)
            situacao_jogo = jogando

        if teclado.key_pressed("RETURN"):
            situacao_jogo = jogando
        elif teclado.key_pressed("M"):
            situacao_jogo = menu

    # ---------------------------------------------------
    # ESTADO 12: ANIMAÇÃO DE MORTE
    # ---------------------------------------------------
    elif situacao_jogo == morrendo:
        desenhar_mapa(lista_paredes, [])
        for m in lista_bugs:
            m["atual"].draw()
        hud_vida.set_curr_frame(2)
        hud_vida.draw()
        
        sprite_morte.x = player_x
        sprite_morte.y = player_y
        sprite_morte.draw()
        
        if sprite_morte.get_curr_frame() < 5:
            sprite_morte.update()
        else:
            tempo_no_chao += dt
            if tempo_no_chao >= 2.0:
                situacao_jogo = game_over

    # ---------------------------------------------------
    # ESTADO 6: GAME OVER
    # ---------------------------------------------------
    elif situacao_jogo == game_over:
        janela.set_background_color((150, 0, 0)) 
        if teclado.key_pressed("ENTER"): 
            situacao_jogo = menu
            vida_atual = 3
            velocidade_bug, lista_bugs = inicializar_bug()

    janela.update()