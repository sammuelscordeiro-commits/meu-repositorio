from PPlay.window import *
from PPlay.mouse import *
from PPlay.animation import * 
from PPlay.sprite import *
from PPlay.sound import *
from player import *
from mapa001 import *
from buguizinho import *
from corredor1 import *
from cube import *
from chefao import *
# --- INICIALIZAÇÕES DO JOGO ---
janela = Window(800, 600)
mouse = Mouse()
teclado = janela.get_keyboard()

# Definição dos Estados do Jogo (Incluindo o Estado Morrendo)
menu, trovao, corredor, jogando, pausado, game_over, vitoria, morrendo = 1, 2, 3, 4, 5, 6, 11, 12
sprite_pause = Sprite("pause.png")
sprite_pause.x = janela.width - sprite_pause.width - 15  # 15 pixels de folga da borda direita
sprite_pause.y = 15

sprite_morte = Sprite("morte.png", 6)
sprite_morte.set_total_duration(0.8)

# Corações ou Barra de Vida (ajuste o caminho do arquivo se necessário)
# Se a sua imagem tem 3 frames na horizontal, passamos 3 colunas e 1 linha:
hud_vida = Sprite("vida_player.png", 3) 

# Variáveis de controle do jogador
vida_atual = 3       # Começa com 3 vidas/corações
vidas_restantes = 3
invencivel = False   # Se True, o player não toma dano
tempo_invencivel = 0 # Cronômetro para o piscar
situacao_jogo = menu
tempo_trovao = 0.0

# Botão do Menu
jogar_botao = Sprite("bot_jog.png")
jogar_botao.x = janela.width/2 - jogar_botao.width/2
jogar_botao.y = janela.height/3 - jogar_botao.height/3

# Inicializa o Player, Monstros e os Sprites de Ataque (10 frames)
# --- ADICIONE ISSO NO TOPO DA SUA MAIN ---
# --- SUAS VARIÁVEIS DE ANTES ---
vida_maxima_dos_bugs = 2  
velocidade_bug, lista_bugs = inicializar_bug()

# --- ADICIONE ESSA VARIÁVEL EXATAMENTE AQUI ---
ondas_limpas = 0  # Conta quantas vezes os monstros foram reinicializados!
configuracao_rodadas = {
    4: {"cubes": 3, "bugs": 2},
    5: {"cubes": 3, "bugs": 2},
    6: {"chefao": True}
}

# 3. Cronômetro (15 minutos = 900 segundos)
tempo_jogo = 15 * 60
vidas_restantes = 3   # O jogador tem 3 tentativas totais
animacao_y, animacao_x, player_atual, player_x, player_y, velocidade = inicializar_player()
ataque_x, ataque_y = inicializar_ataque()

# VARIÁVEL DO MAPA ATUAL:
# O jogo começa no Menu, então a lista de paredes começa vazia.
# Ela será preenchida dinamicamente nas trocas de estados dentro do while True!
lista_paredes = []

game_over_png = Sprite("gameover_png.png")
morrendo_png = Sprite("morrendo_png.png")
historia = Sprite("historia_png2.png")
tutorial_butao = Sprite("tut_png.png")
tutorial_butao.x = jogar_botao.x
tutorial_butao.y = jogar_botao.y +100
tutorial = Sprite("tutorial_png.png")
mapa_001_png = Sprite("mapa_001_png.png")
corredor_png =Sprite("corredor_png.png")
corredor_png.y = 200
vitoria_png = Sprite("youwin_png.png")

def inicializar_onda(rodada):
    nova_lista = []
    if rodada <= 3:
        # Apenas bugs (sua lógica original)
        _, bugs = inicializar_bug()
        return bugs
    elif rodada == 4 or rodada == 5:
        # 3 Cubes + 2 Bugs
        for i in range(3):
            nova_lista.append(criar_cube(100 + i*50, 100))
        _, bugs = inicializar_bug()
        return nova_lista + bugs[:2] # Adiciona apenas 2 bugs
    elif rodada == 6:
        return [inicializar_chefao()]
    return []

processou_morte = False
desenhaTutor = False
# O "True" aqui dentro ativa o loop automaticamente!
musica_fundo = Sound("musica.wav") 
musica_fundo.play()
tempo_da_musica = 0.0

tempo_acumulado=0
cont_frames=0
fps_atual=0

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
        tutorial_butao.draw()
        if desenhaTutor :
            tutorial.draw()
            if teclado.key_pressed("ENTER"):
                desenhaTutor = False
        else:
            if mouse.is_button_pressed(1):
                if mouse.is_over_object(jogar_botao):
                    janela.delay(150) # Evita cliques fantasmas
                    situacao_jogo = trovao 
                    tempo_trovao = 0.0
            if mouse.is_button_pressed(1):
                if mouse.is_over_object(tutorial_butao):
                    desenhaTutor = True

    # ---------------------------------------------------
    # ESTADO 2: TROVÃO
    # ---------------------------------------------------
    elif situacao_jogo == trovao:
        tempo_trovao = rodar_trovao(dt, tempo_trovao, janela)
        
        if tempo_trovao >= 1.5:
            historia.draw()
            # TESTE: Vamos ver se o teclado funciona fora do key_pressed
            if teclado.key_pressed("ENTER"):
                print("Espaço detectado!") # Verifique o terminal
                situacao_jogo = corredor
                animacao_y, animacao_x, player_atual, player_x, player_y, velocidade = inicializar_player()
                player_x = 60
                player_y = 275
                lista_paredes = list(inicializar_corredor_visual())

    # ---------------------------------------------------
    # ESTADO 3: CORREDOR
    # ---------------------------------------------------
    elif situacao_jogo == corredor: 
        janela.set_background_color((0,0,0))
        corredor_png.draw()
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
    # ---------------------------------------------------
    # ESTADO: JOGANDO (Onde tudo acontece)
    # ---------------------------------------------------
    elif situacao_jogo == jogando:
        janela.set_background_color((0, 110, 0))
        mapa_001_png.draw()
        #--- 0. DEBUG (F4) ---
        if teclado.key_pressed("K"):
            ondas_limpas = 9 
            lista_bugs = []
            print("Saltando para a Rodada 8...")
            
        # --- 1. CRONÔMETRO ---
        tempo_jogo -= dt
        if tempo_jogo <= 0:
            situacao_jogo = game_over
        janela.draw_text(f"TEMPO: {int(tempo_jogo//60):02d}:{int(tempo_jogo%60):02d}", 600, 50, size=20, color=(255, 255, 255))
        
        # --- 2. CONTROLE DE PAUSA ---
        if teclado.key_pressed("ESCAPE") or teclado.key_pressed("P") or (mouse.is_button_pressed(1) and mouse.is_over_object(sprite_pause)):
            janela.delay(150)
            situacao_jogo = pausado

        # --- 3. MOVIMENTAÇÃO DO PLAYER ---
        animacao_y, animacao_x, player_atual, player_x, player_y, velocidade, invencivel, tempo_invencivel = mover_player(
            dt, janela, teclado, animacao_y, animacao_x, ataque_x, ataque_y, player_atual, player_x, player_y, velocidade, lista_paredes, invencivel, tempo_invencivel
        )
        # --- ADICIONE ISTO PARA GERIR A INVENCIBILIDADE ---
        if invencivel:
            tempo_invencivel += dt
            # Define o tempo de invulnerabilidade (ex: 1.5 segundos)
            if tempo_invencivel >= 2.0:
                invencivel = False
                tempo_invencivel = 0.0
        # --- 4. ATUALIZAÇÃO DOS INIMIGOS (SEPARAÇÃO SEGURA) ---
        # Filtramos antes para processar cada um apenas uma vez
        bugs_reais = [m for m in lista_bugs if "stunado" in m]
        cubes_reais = [m for m in lista_bugs if "stunado" not in m]

        if len(bugs_reais) > 0:
            mover_bug(dt, bugs_reais, player_x, player_y, velocidade_bug)
        
        for c in cubes_reais:
            atualizar_cube(c, player_x, player_y, dt)
        
        # Atualiza a lista principal
        lista_bugs = bugs_reais + cubes_reais
        
        # --- 5. COMBATE ---
        # --- 5. COMBATE ---
        import player
        
        # 1. Combate do Player contra os Monstros (Dano nos inimigos)
        atacando_retorno, vida_atual, invencivel = gerenciar_combate_bugs(
            lista_bugs, player_x, player_y, player_atual, ataque_x, ataque_y, 
            player.atacando, invencivel, tempo_invencivel, vida_atual
        )
        player.atacando = atacando_retorno
        
        # 2. Combate dos Monstros contra o Player (Dano no player)
        # Vamos processar TODOS os inimigos aqui, não importa se são Cube ou Bug
        # --- Processamento de Dano (Monstros x Player) ---
        # --- 2. Combate dos Monstros contra o Player ---
        for m in lista_bugs:
            if m is None or not m.get("vivo", True): 
                continue
            
            # 1. DEFINIÇÃO DA CAIXA DE COLISÃO (O "Grid" ou "Área de impacto")
            # Aumente o valor de 'tol' se quiser que o inimigo precise estar mais perto para bater
            tol = 30 
            
            colidindo_x = (player_x > m["x"] - tol) and (player_x < m["x"] + tol)
            colidindo_y = (player_y > m["y"] - tol) and (player_y < m["y"] + tol)
            colidindo = colidindo_x and colidindo_y

            # 2. Dano ao Cube (se o player atacar)
            if m.get("tipo") == "cube":
                if player.atacando and colidindo:
                    receber_dano(m, 1)
                    player.atacando = False 
                
                if m.get("levando_dano"):
                    m["timer_dano"] += dt
                    if m["timer_dano"] > 0.5:
                        m["levando_dano"] = False
                        m["timer_dano"] = 0.0

            # 3. Dano ao Player (LÓGICA CORRIGIDA)
            # Agora ele só tira vida se:
            # A) O player NÃO estiver invencível
            # B) O player e o monstro estiverem sobrepostos (colidindo)
            # C) O monstro ESTIVER no estado de "atacando"
            if not invencivel and colidindo and m.get("atacando", False):
                vida_atual -= 1
                invencivel = True
                tempo_invencivel = 0.0
        # --- LIMPEZA DE MORTOS ---
        # Filtra a lista, mantendo apenas quem tem a chave "vivo" como True
        lista_bugs = [m for m in lista_bugs if m.get("vivo", True)]
        
        # --- 6. GESTÃO DE ONDAS ---
        if len(lista_bugs) == 0:
            print("Lista vazia! Próxima fase.")
            # ... resto do código ...
        # --- 6. GESTÃO DE ONDAS ---
        if len(lista_bugs) == 0:
            ondas_limpas += 1
            
            # --- Rodadas 1 a 3 ---
            if ondas_limpas <= 3:
                velocidade_bug = min(velocidade_bug + 20, 300)
                _, lista_bugs = inicializar_bug()
                for m in lista_bugs: 
                    m["vida"] = 2 + ondas_limpas
                    m["vivo"] = True # GARANTIA: reativa o status
            
            # --- Rodadas 4 a 6 (Adicionado a 6 aqui) ---
            elif ondas_limpas <= 6:
                cubes = [criar_cube(100 + i*150, 100 + i*100) for i in range(3)]
                _, bugs_extras = inicializar_bug()
                # Garante que os bugs tenham as chaves necessárias
                for b in bugs_extras[:2]:
                    b["vivo"] = True
                lista_bugs = cubes + bugs_extras[:2]
                
            # --- Rodada 7: CHEFÃO ---
            elif ondas_limpas == 7:
                lista_bugs = [inicializar_chefao()]
                
            # --- Rodada 8: DESAFIO FINAL ---
            elif ondas_limpas == 8:
                chefao = inicializar_chefao()
                chefao["vida"] = 15
                lista_bugs = [chefao, criar_cube(200, 200), criar_cube(600, 400)]
                
            elif ondas_limpas > 8:
                #if player_atual ser maioir que o y da borda com a porta aberta 
                situacao_jogo = vitoria

        # --- 7. DESENHO ---
        desenhar_mapa(lista_paredes, [])
        for m in lista_bugs:
            if m.get("tipo") == "cube":
                desenhar_cube(m)
            elif "atual" in m:
                if not m.get("stunado", False) or (int(m.get("tempo_stun", 0) / 0.1) % 2 == 0):
                    m["atual"].draw()

        player_atual.x, player_atual.y = player_x, player_y
        if not invencivel or (int(tempo_invencivel / 0.1) % 2 == 0):
            player_atual.draw()

        # HUD
        if vida_atual >= 3: hud_vida.set_curr_frame(0)
        elif vida_atual == 2: hud_vida.set_curr_frame(1)
        elif vida_atual == 1: hud_vida.set_curr_frame(2)
        hud_vida.draw()
        sprite_pause.draw()

        # --- 8. LÓGICA DE MORTE ---
        # --- 8. LÓGICA DE MORTE (LIMPA) ---
        if vida_atual <= 0 and situacao_jogo == jogando:
            # Apenas muda o estado, não subtrai vida aqui!
            situacao_jogo = morrendo
            sprite_morte.set_curr_frame(0)
            tempo_no_chao = 0.0
            processou_morte = False # Garante que a trava esteja limpa
   # ---------------------------------------------------
    # ESTADO 12: ANIMAÇÃO DE MORTE
    # ---------------------------------------------------
    elif situacao_jogo == morrendo:
        morrendo_png.draw()
        # O hud_vida aqui deve ser baseado no que restou
        # (se ele ainda não subtraiu, mostra a vida atual)
        
        sprite_morte.x = player_x
        sprite_morte.y = player_y
        sprite_morte.draw()
        
        if sprite_morte.get_curr_frame() < 5:
            sprite_morte.update()
        else:
            tempo_no_chao += dt
            if tempo_no_chao >= 2.0 and not processou_morte:
                vidas_restantes -= 1 # Subtrai a vida APENAS AQUI
                processou_morte = True 
                
        if processou_morte:
            if vidas_restantes > 0:

                if teclado.key_pressed("ENTER"):
                    vida_atual = 3 # Reseta a vida do player
                    player_x, player_y = 400, 300
                    sprite_morte.set_curr_frame(0)
                    tempo_no_chao = 0.0
                    processou_morte = False 
                    situacao_jogo = jogando 
            else:
                situacao_jogo = game_over
    # ---------------------------------------------------
    # ESTADO 6: GAME OVER
    # ---------------------------------------------------
    elif situacao_jogo == game_over:
        janela.set_background_color((150, 0, 0))
        game_over_png.draw() 
            
        if teclado.key_pressed("ENTER"): 
            # 1. Reset de Controle
            situacao_jogo = menu
            tempo_jogo = 15 * 60
            
            # 2. Reset de Progressão
            ondas_limpas = 0 
            vidas_restantes = 3
            
            # 3. Reset do Player
            vida_atual = 3
            animacao_y, animacao_x, player_atual, player_x, player_y, velocidade = inicializar_player()
            
            # 4. Reset dos Inimigos
            velocidade_bug = 100 # Volte a velocidade para o padrão inicial
            _, lista_bugs = inicializar_bug()
            
            # 5. Delay para evitar que o "ENTER" seja lido instantaneamente no menu
            janela.delay(300)
    
    elif situacao_jogo == pausado:
            mapa_001_png.draw()
            desenhar_mapa(lista_paredes, [])
            janela.draw_text(f"TEMPO: {int(tempo_jogo//60):02d}:{int(tempo_jogo%60):02d}", 600, 50, size=20, color=(255, 255, 255))
            
            for m in lista_bugs:
                if m.get("tipo") == "cube":
                    # Reutilizamos a lógica de desenho do Cube para garantir que 
                    # ele apareça na posição e com o sprite correto
                    desenhar_cube(m)
                elif "atual" in m:
                    # Desenho padrão para os outros bugs
                    m["atual"].draw()
            
            player_atual.draw()
            hud_vida.draw()
            sprite_pause.draw() 
            
            if mouse.is_button_pressed(1) and mouse.is_button_pressed(1) and mouse.is_over_object(sprite_pause):
                janela.delay(150)
                situacao_jogo = jogando

    elif situacao_jogo == vitoria:
        janela.set_background_color((150, 0, 0))
        vitoria_png.draw()
            
        if teclado.key_pressed("ENTER"): 
            # 1. Reset de Controle
            situacao_jogo = menu
            tempo_jogo = 15 * 60
            
            # 2. Reset de Progressão
            ondas_limpas = 0 
            vidas_restantes = 3
            
            # 3. Reset do Player
            vida_atual = 3
            animacao_y, animacao_x, player_atual, player_x, player_y, velocidade = inicializar_player()
            
            # 4. Reset dos Inimigos
            velocidade_bug = 100 
            _, lista_bugs = inicializar_bug()
            
            # 5. Delay para evitar o clique fantasma ao voltar pro menu
            janela.delay(300)
    
    tempo_acumulado += janela.delta_time()
    cont_frames += 1
    if tempo_acumulado >= 1.0:
        fps_atual = cont_frames
        tempo_acumulado=0
        cont_frames=0
    janela.draw_text(f"FPS: {fps_atual}",10,50, size=20,color=(255,255,255))
        
    tempo_da_musica += dt
    if tempo_da_musica >= 78.0: 
        musica_fundo.play()
        tempo_da_musica = 0    

    janela.update()