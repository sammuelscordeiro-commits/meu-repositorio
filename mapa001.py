from PPlay.sprite import *

def inicializar_mapa1():
    lista_paredes = []
    # Como as portas agora são apenas buracos vazios, não precisamos da lista_portas!
    lista_portas = [] 

    # --- 1. PAREDES LATERAIS (EIXO Y ocupa tudo, de 0 a 11) ---
    for j in range(12):
        y_pos = j * 50
        
        # Borda Esquerda completa
        bloco_esq = Sprite("borda_esq.png")
        bloco_esq.x = 0
        bloco_esq.y = y_pos
        lista_paredes.append(bloco_esq)
        
        # Borda Direita completa
        bloco_dir = Sprite("borda_dir.png")
        bloco_dir.x = 800 - 50
        bloco_dir.y = y_pos
        lista_paredes.append(bloco_dir)

    # --- 2. PAREDES DE CIMA E DE BAIXO (EIXO X vai de 1 a 14) ---
    for i in range(1, 15):
        x_pos = i * 50
        
        # Se for o bloco 7 ou 8 (meio da tela), PULAMOS! (Ausência de borda)
        if i == 7 or i == 8:
            continue # Pula e deixa o buraco para o player passar
            
        else:
            # Blocos normais de parede nas pontas
            bloco_cima = Sprite("borda_cim.png")
            bloco_cima.x = x_pos
            bloco_cima.y = 0
            lista_paredes.append(bloco_cima)
            
            bloco_baixo = Sprite("borda_bai.png")
            bloco_baixo.x = x_pos
            bloco_baixo.y = 600 - 50
            lista_paredes.append(bloco_baixo)

    return lista_paredes, lista_portas

def desenhar_mapa(lista_paredes, lista_portas):
    # --- DESENHAR PAREDES (CORRIGIDO PARA SUB-LISTAS) ---
    for item in lista_paredes:
        if isinstance(item, list):  # Se for uma sublista de blocos
            for parede in item:
                parede.draw()
        else:  # Se for um bloco de parede direto
            item.draw()

    # --- DESENHAR PORTAS (CASO PRECISE DA MESMA TRAVA) ---
    for item in lista_portas:
        if isinstance(item, list):
            for porta in item:
                porta.draw()
        else:
            item.draw()