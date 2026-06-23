from PPlay.sprite import *

# ===================================================
# MEMÓRIAS GLOBAIS DE INPUT E ESTADO
# ===================================================
ultima_direcao_x = None
ultima_direcao_y = None

atacando = False
tempo_ataque = 0
duracao_ataque = 0.25      # Tempo total do ataque em segundos
direcao_olhando = "BAIXO"   # Começa olhando para baixo
# NOVA VARIÁVEL DE TRAVA DE TECLADO
espaco_pressionado_no_frame_anterior = False

def inicializar_player():
    """Inicializa as animações de movimento padrão do jogador"""
    # Lembra de ajustar o nome do arquivo se o seu for diferente!
    animacao_x = Sprite("player_correndo_x.png", 6)  
    animacao_y = Sprite("player_correndo_y.png", 6)  
    
    animacao_x.set_total_duration(400)
    animacao_y.set_total_duration(400)
    
    player_atual = animacao_y  # Começa com a animação olhando para baixo
    
    # Posições e velocidade iniciais de segurança
    player_x = 375
    player_y = 300
    velocidade = 200
    
    return animacao_y, animacao_x, player_atual, player_x, player_y, velocidade

def inicializar_ataque():
    """Carrega os sprite sheets de ataque (10 frames cada)"""
    ataque_x = Sprite("ataque_x.png", 10)  # 5 frames Cima->Baixo, 5 Baixo->Cima
    ataque_y = Sprite("ataque_y.png", 10)  # 5 frames Direita, 5 Esquerda
    
    # 250 milissegundos para rodar os 5 frames bem rápido
    ataque_x.set_total_duration(500)
    ataque_y.set_total_duration(500)
    
    return ataque_x, ataque_y

def mover_player(dt, janela, teclado, animacao_y, animacao_x, ataque_x, ataque_y, player_atual, player_x, player_y, velocidade, lista_paredes, invencivel=False, tempo_invencivel=0.0):
    global ultima_direcao_x, ultima_direcao_y, atacando, tempo_ataque, direcao_olhando
    global espaco_pressionado_no_frame_anterior

    duracao_ataque = 0.5
    espaco_apertado_agora = teclado.key_pressed("SPACE")

    # ---------------------------------------------------
    # CONTROLE DO ESTADO DE ATAQUE
    # ---------------------------------------------------
    if atacando:
        tempo_ataque += dt
        player_atual.update()
        player_atual.x = player_x
        player_atual.y = player_y

        frame_atual = player_atual.get_curr_frame()
        if direcao_olhando == "BAIXO":
            if frame_atual < 0 or frame_atual > 4: player_atual.set_curr_frame(4)
        elif direcao_olhando == "CIMA":
            if frame_atual < 5 or frame_atual > 9: player_atual.set_curr_frame(9)
        elif direcao_olhando == "DIREITA":
            if frame_atual < 0 or frame_atual > 4: player_atual.set_curr_frame(4)
        elif direcao_olhando == "ESQUERDA":
            if frame_atual < 5 or frame_atual > 9: player_atual.set_curr_frame(9)


        if tempo_ataque >= duracao_ataque:
            atacando = False
            espaco_pressionado_no_frame_anterior = espaco_apertado_agora
            
            # FORÇAR O RESET PARA O ESTADO DE MOVIMENTO CORRETO
            player_atual = animacao_x if direcao_olhando in ["ESQUERDA", "DIREITA"] else animacao_y
            player_atual.set_curr_frame(0) # Adicione isso para garantir que ele não fique no frame final do ataque
            
            # Adicione também uma atualização forçada da posição
            player_atual.x = player_x
            player_atual.y = player_y

        return animacao_y, animacao_x, player_atual, player_x, player_y, velocidade, invencivel, tempo_invencivel
    else:
        if espaco_apertado_agora and not espaco_pressionado_no_frame_anterior:
            atacando = True
            tempo_ataque = 0
            espaco_pressionado_no_frame_anterior = True
            ataque_x.x = ataque_y.x = player_x
            ataque_x.y = ataque_y.y = player_y
            
            if direcao_olhando == "BAIXO":
                player_atual = ataque_y; player_atual.set_curr_frame(0)
            elif direcao_olhando == "CIMA":
                player_atual = ataque_y; player_atual.set_curr_frame(5)
            elif direcao_olhando == "DIREITA":
                player_atual = ataque_x; player_atual.set_curr_frame(0)
            elif direcao_olhando == "ESQUERDA":
                player_atual = ataque_x; player_atual.set_curr_frame(5)

            return animacao_y, animacao_x, player_atual, player_x, player_y, velocidade, invencivel, tempo_invencivel

        if not espaco_apertado_agora:
            espaco_pressionado_no_frame_anterior = False

        # ---------------------------------------------------
        # MOVIMENTAÇÃO PADRÃO
        # ---------------------------------------------------
        andou_x = andou_y = False
        dx = dy = 0
        press_direita = teclado.key_pressed("RIGHT") or teclado.key_pressed("D")
        press_esquerda = teclado.key_pressed("LEFT") or teclado.key_pressed("A")
        press_baixo = teclado.key_pressed("DOWN") or teclado.key_pressed("S")
        press_cima = teclado.key_pressed("UP") or teclado.key_pressed("W")

        if press_direita and not press_esquerda: ultima_direcao_x = "DIREITA"
        elif press_esquerda and not press_direita: ultima_direcao_x = "ESQUERDA"
        elif not press_direita and not press_esquerda: ultima_direcao_x = None

        if ultima_direcao_x == "DIREITA":
            dx = velocidade * dt; player_atual = animacao_x; direcao_olhando = "DIREITA"
            animacao_x.update()
            if animacao_x.get_curr_frame() < 3 or animacao_x.get_curr_frame() > 5: animacao_x.set_curr_frame(3)
            andou_x = True
        elif ultima_direcao_x == "ESQUERDA":
            dx = -velocidade * dt; player_atual = animacao_x; direcao_olhando = "ESQUERDA"
            animacao_x.update()
            if animacao_x.get_curr_frame() < 0 or animacao_x.get_curr_frame() > 2: animacao_x.set_curr_frame(0)
            andou_x = True

        if press_baixo and not press_cima: ultima_direcao_y = "BAIXO"
        elif press_cima and not press_baixo: ultima_direcao_y = "CIMA"
        elif not press_baixo and not press_cima: ultima_direcao_y = None

        if ultima_direcao_y == "BAIXO":
            dy = velocidade * dt; direcao_olhando = "BAIXO"
            if not andou_x: player_atual = animacao_y
            animacao_y.update()
            if animacao_y.get_curr_frame() < 0 or animacao_y.get_curr_frame() > 2: animacao_y.set_curr_frame(0)
            andou_y = True
        elif ultima_direcao_y == "CIMA":
            dy = -velocidade * dt; direcao_olhando = "CIMA"
            if not andou_x: player_atual = animacao_y
            animacao_y.update()
            if animacao_y.get_curr_frame() < 3 or animacao_y.get_curr_frame() > 5: animacao_y.set_curr_frame(3)
            andou_y = True

        # ... (cálculo de dx, dy e normalização diagonal) ...

        if dx != 0 and dy != 0: dx *= 0.7071; dy *= 0.7071

        # --- RESTAURAÇÃO DA COLISÃO PREDITIVA ---
        
        # 1. Colisão X
        proximo_x = player_x + dx
        colidiu_x = False
        # Pega o sprite atual para checar as dimensões
        sprite_checa = player_atual 
        
        for item in lista_paredes:
            # Lógica para tratar listas de paredes ou parede única
            paredes = item if isinstance(item, list) else [item]
            for parede in paredes:
                if (proximo_x + 10 < parede.x + parede.width and
                    proximo_x + sprite_checa.width - 10 > parede.x and
                    player_y + 30 < parede.y + parede.height and
                    player_y + sprite_checa.height > parede.y):
                    colidiu_x = True
                    break
            if colidiu_x: break
                
        if not colidiu_x:
            player_x = proximo_x

        # 2. Colisão Y
        proximo_y = player_y + dy
        # --- TRAVA DE TETO (Ajuste o 50 para a altura da sua porta/limite) ---
        LIMITE_TETO = 20 
        if proximo_y < LIMITE_TETO:
            proximo_y = LIMITE_TETO
            
        # --- TRAVA DE CHÃO (Opcional: 600 é a altura da janela) ---
        if proximo_y > (janela.height - sprite_checa.height):
            proximo_y = janela.height - sprite_checa.height
        colidiu_y = False
        for item in lista_paredes:
            paredes = item if isinstance(item, list) else [item]
            for parede in paredes:
                if (player_x + 10 < parede.x + parede.width and
                    player_x + sprite_checa.width - 10 > parede.x and
                    proximo_y + 30 < parede.y + parede.height and
                    proximo_y + sprite_checa.height > parede.y):
                    colidiu_y = True
                    break
            if colidiu_y: break
                
        if not colidiu_y:
            player_y = proximo_y

    # Atualiza posição dos sprites
        animacao_x.x = animacao_y.x = player_x
        animacao_x.y = animacao_y.y = player_y

        # ALTERAÇÃO AQUI: Só reseta o frame se NÃO estiver atacando
        # Isso evita que o jogo force o frame 0/3 enquanto você ainda está 
        # processando a finalização do ataque ou em colisão.
        if not atacando and not andou_x and not andou_y:
            player_atual.set_curr_frame(3 if player_atual.get_curr_frame() >= 3 else 0)

    return animacao_y, animacao_x, player_atual, player_x, player_y, velocidade, invencivel, tempo_invencivel

def aplicar_dano_do_cubot(vida_atual, invencivel, player_x, player_y, cubot_x, cubot_y):
    """
    Calcula se o player deve tomar dano de um cubot.
    Retorna (nova_vida, nova_invencibilidade)
    """
    # Se já estiver invencível, não faz nada
    if invencivel:
        return vida_atual, invencivel
    
    # Define a distância mínima para colisão (ajuste conforme o tamanho dos sprites)
    distancia_colisao = 40 
    
    # Verifica a distância entre os dois usando Teorema de Pitágoras ou simples diferença
    # Se você quiser algo mais preciso, use a distância absoluta
    if abs(player_x - cubot_x) < distancia_colisao and abs(player_y - cubot_y) < distancia_colisao:
        print("Player recebeu dano do Cubot!")
        return vida_atual - 1, True  # Retorna vida reduzida e ativa invencibilidade
        
    return vida_atual, invencivel