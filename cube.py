from PPlay.sprite import Sprite
import math

def criar_cube(x, y):
    return {
        "tipo": "cube",                 # Identificador para a main.py ignorar as lógicas de Bug
        "sprite_x": Sprite("cube_correndo_x.png", 6),
        "sprite_y": Sprite("cube_correndo_y.png", 6),
        "atk": Sprite("cube_atk.png", 4),
        "x": x, 
        "y": y,
        "velocidade": 120,
        "atacando": False,
        "preparando_ataque": False,     # Estado de carregamento do ataque
        "timer_ataque": 0,    # Tempo dentro do ataque
        "cooldown": 0,             # Timer unificado
        "vida": 3,
        "vivo": True,
        "levando_dano": False,
        "timer_dano": 0
    }

def atualizar_cube(bot, player_x, player_y, dt):
    if not bot.get("vivo", True): return

    # 1. COOLDOWN (Pausa após o ataque terminar)
    if bot.get("cooldown", 0) > 0:
        bot["cooldown"] -= dt
        return

    distancia = math.sqrt((player_x - bot["x"])**2 + (player_y - bot["y"])**2)

    # 2. ESTADO DE CARREGAMENTO (O "esperar 3 segundos")
    if bot.get("preparando", False):
        bot["timer_ataque"] += dt
        
        # O Cubot fica parado aqui por 5 segundos
        if bot["timer_ataque"] >= 1.0:
            bot["preparando"] = False
            bot["atacando"] = True
            bot["timer_ataque"] = 0
        return # O "return" aqui impede qualquer movimento

    # 3. ESTADO DE ATAQUE (Executa o dano)
    if bot.get("atacando", False):
        bot["timer_ataque"] += dt
        # Animação
        frame = int(min(bot["timer_ataque"] / 0.1, 3))
        bot["atk"].set_curr_frame(frame)
        
        # Aplica o dano no meio da animação (ex: 0.2s)
        if bot["timer_ataque"] >= 0.2 and not bot.get("dano_aplicado", False):
            # AQUI: Lógica de dano ao player
            bot["dano_aplicado"] = True
            
        if bot["timer_ataque"] >= 0.4:
            bot["atacando"] = False
            bot["dano_aplicado"] = False
            bot["timer_ataque"] = 0
            bot["cooldown"] = 1.5 # Tempo de respiro após o soco
        return

    # 4. INICIAR (Se chegar perto, começa a carregar)
    if distancia <= 50:
        bot["preparando"] = True
        bot["timer_ataque"] = 0
        return

    # 5. MOVIMENTAÇÃO (Só acontece se não estiver preparando nem atacando)
    
    if 40 < distancia < 200:
        if player_x > bot["x"]: bot["x"] += bot["velocidade"] * dt
        elif player_x < bot["x"]: bot["x"] -= bot["velocidade"] * dt
        if player_y > bot["y"]: bot["y"] += bot["velocidade"] * dt
        elif player_y < bot["y"]: bot["y"] -= bot["velocidade"] * dt
    
    if bot.get("levando_dano"):
        bot["timer_dano"] += dt
        
        # O Cubot fica invencível enquanto timer_dano < 2.0
        # O efeito de piscar ocorre aqui:
        if bot["timer_dano"] >= 2.0:
            bot["levando_dano"] = False
            bot["timer_dano"] = 0.0
    


def receber_dano(bot, dano):
    if not bot.get("levando_dano", False):
        bot["vida"] -= dano
        bot["levando_dano"] = True
        bot["timer_dano"] = 0.0  # Resetamos o tempo de dano
        
        if bot["vida"] <= 0:
            bot["vivo"] = False

def desenhar_cube(bot):
    if not bot["vivo"]: return

    # Efeito de piscar
    if bot["levando_dano"]:
        if int(bot["timer_dano"] * 10) % 2 == 0:
            return 

    # Lógica de seleção e Offset
    # Se estiver atacando, usamos o sprite de 128px. 
    # O offset corrige a diferença (128 - 64) / 2 = 32 pixels.
    if bot["atacando"] or bot["preparando_ataque"]:
        sprite_atual = bot["atk"]
        offset_x = -32 # Desloca para a esquerda para centralizar o frame maior
        offset_y = -32 # Desloca para cima para centralizar o frame maior
    else:
        sprite_atual = bot["sprite_y"] # Ou sprite_x dependendo da direção
        offset_x = 0
        offset_y = 0

    # Aplica a posição original do bot + o ajuste do sprite
    sprite_atual.x = bot["x"] + offset_x
    sprite_atual.y = bot["y"] + offset_y
    
    sprite_atual.update()
    sprite_atual.draw()