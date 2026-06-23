from PPlay.sprite import *

def inicializar_corredor_visual():
    """Cria um corredor horizontal estreito no centro da tela"""
    lista_paredes_corredor = []
    
    # 1. TETO E CHÃO ESTREITOS (Ao longo de todo o eixo X)
    for i in range(16):
        x_pos = i * 50
        
        # Bloco do teto (trazido mais para baixo, no Y=200)
        bloco_cima = Sprite("borda_cim.png")
        bloco_cima.x = x_pos
        bloco_cima.y = 200
        lista_paredes_corredor.append(bloco_cima)
        
        # Bloco do chão (trazido mais para cima, no Y=400)
        bloco_baixo = Sprite("borda_bai.png")
        bloco_baixo.x = x_pos
        bloco_baixo.y = 400
        lista_paredes_corredor.append(bloco_baixo)

    # 2. PAREDE DA ESQUERDA (Apenas para fechar o fundo do corredor estreito)
    # Ela só precisa ir do teto (200) até o chão (400)
    # Como cada bloco tem 50px de altura: criamos nos Y=200, Y=250, Y=300, Y=350 e Y=400
    for y_pos in range(200, 450, 50):
        bloco_esq = Sprite("borda_esq.png")
        bloco_esq.x = 0
        bloco_esq.y = y_pos
        lista_paredes_corredor.append(bloco_esq)
            
    return lista_paredes_corredor

def inicializar_corredor2_visual():
    """Cria um corredor horizontal estreito no centro da tela"""
    lista_paredes_corredor = []
    
    # 1. TETO E CHÃO ESTREITOS (Ao longo de todo o eixo X)
    for i in range(16):
        x_pos = i * 50
        
        # Bloco do teto (trazido mais para baixo, no Y=200)
        bloco_cima = Sprite("borda_cim.png")
        bloco_cima.x = x_pos
        bloco_cima.y = 200
        lista_paredes_corredor.append(bloco_cima)
        
        # Bloco do chão (trazido mais para cima, no Y=400)
        bloco_baixo = Sprite("borda_bai.png")
        bloco_baixo.x = x_pos
        bloco_baixo.y = 400
        lista_paredes_corredor.append(bloco_baixo)

    # 2. PAREDE DA ESQUERDA (Apenas para fechar o fundo do corredor estreito)
    # Ela só precisa ir do teto (200) até o chão (400)
    # Como cada bloco tem 50px de altura: criamos nos Y=200, Y=250, Y=300, Y=350 e Y=400
    for y_pos in range(200, 450, 50):
        bloco_esq = Sprite("borda_esq.png")
        bloco_esq.x = 0
        bloco_esq.y = y_pos
        lista_paredes_corredor.append(bloco_esq)
            
    return lista_paredes_corredor

def rodar_trovao(dt, tempo_trovao, janela):
    """Faz a tela piscar alternando entre verde neon e vermelho hacker"""
    tempo_trovao += dt
    
    # Mantemos o ritmo frenético multiplicando por 15
    if int(tempo_trovao * 15) % 2 == 0:
        janela.set_background_color((57, 255, 20))   # Verde Neon / Elétrico 
    else:
        janela.set_background_color((255, 0, 50))    # Vermelho Alerta / Curto-circuito 
        
    return tempo_trovao

# Adicione 'ataque_x' e 'ataque_y' logo após o 'player_atual' na definição da função:
def rodar_corredor(dt, janela, teclado, mover_player, desenhar_mapa, animacao_y, animacao_x, ataque_x, ataque_y, player_atual, player_x, player_y, velocidade, lista_paredes, invencivel=False, tempo_invencivel=0.0):
    """
    Controla o estado do corredor horizontal estreito:
    Lê os comandos, move o player (com suporte a ataque), limpa a tela e renderiza tudo.
    """
    
    # 1. Move o jogador passando e recebendo as novas variáveis de invencibilidade
    # LINHA 85 ENTEIRA CORRIGIDA: Usando apenas os nomes limpos e reais!
    animacao_y, animacao_x, player_atual, player_x, player_y, velocidade, invencivel, tempo_invencivel = mover_player(
            dt, janela, teclado, animacao_y, animacao_x, ataque_x, ataque_y, player_atual, player_x, player_y, velocidade, lista_paredes, invencivel, tempo_invencivel
        )
    
    # 2. Desenha o mapa do corredor (as paredes de cima, de baixo e da esquerda)
    desenhar_mapa(lista_paredes, [])
    
    # 3. Desenha o frame atual do jogador na tela
    player_atual.draw()
    
    # 4. Devolve os dados atualizados para o loop principal (main), incluindo as novas variáveis
    return animacao_y, animacao_x, player_atual, player_x, player_y, velocidade, invencivel, tempo_invencivel