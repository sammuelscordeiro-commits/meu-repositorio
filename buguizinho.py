from PPlay.animation import * 
from PPlay.sprite import *

def inicializar_bug():
    lista_bugs = []
    posicoes_iniciais = [
        {"x": 100, "y": 125},
        {"x": 400, "y": 255},
        {"x": 600, "y": 385},
        {"x": 200, "y": 515}
    ]

    for pos in posicoes_iniciais:
        m_dir = Animation("bugdireita.png", 3)
        m_esq = Animation("bugesquerda.png", 3)
        m_dir.set_sequence_time(1, 2, 150, True)
        m_esq.set_sequence_time(1, 2, 150, True)
        
        novo_monstro = {
            "dir": m_dir,
            "esq": m_esq,
            "atual": m_dir,
            "x": pos["x"],
            "y": pos["y"],
            "perseguindo": False,
            "sentido": 1,
            # --- ATUALIZADO: Começam com 2 de vida na primeira vez ---
            "vida": 2,            
            "stunado": False,     
            "tempo_stun": 0.0     
        }
        lista_bugs.append(novo_monstro)

    velocidade_bug = 300
    return velocidade_bug, lista_bugs

def mover_bug(dt, lista_monstros, player_x, player_y, velocidade_monstro):
    for m in lista_monstros:
        
        # === TRAVA DO HIT (1 SEGUNDO PARADO E CONGELADO) ===
        if m["stunado"]:
            m["tempo_stun"] += dt
            if m["tempo_stun"] >= 1.0: 
                m["stunado"] = False
                m["tempo_stun"] = 0.0
                
            m["dir"].x = m["esq"].x = m["x"]
            m["dir"].y = m["esq"].y = m["y"]
            continue 
        # ===================================================

        if abs(m["y"] - player_y) <= 40:
            m["perseguindo"] = True
        else:
            m["perseguindo"] = False

        if m["perseguindo"]:
            if abs(m["x"] - player_x) <= 5:
                m["atual"].set_curr_frame(0)
            else:
                if m["x"] < player_x:
                    m["x"] += velocidade_monstro * dt
                    m["atual"] = m["dir"]
                elif m["x"] > player_x:
                    m["x"] -= velocidade_monstro * dt
                    m["atual"] = m["esq"]
                
                m["atual"].update()
                if m["atual"].get_curr_frame() == 0:
                    m["atual"].set_curr_frame(1)
        else:
            m["x"] += (velocidade_monstro * m["sentido"]) * dt
            if m["sentido"] == 1:
                m["atual"] = m["dir"]
            else:
                m["atual"] = m["esq"]
                
            m["atual"].update()
            if m["atual"].get_curr_frame() == 0:
                m["atual"].set_curr_frame(1)

            if m["x"] >= 750 - m["atual"].width:  
                m["sentido"] = -1
                m["x"] = 750 - m["atual"].width   
            elif m["x"] <= 50:                    
                m["sentido"] = 1
                m["x"] = 50                       

        m["dir"].x = m["esq"].x = m["x"]
        m["dir"].y = m["esq"].y = m["y"]

    return lista_monstros

# === NOVA FUNÇÃO DE DAMAGE (RETORNA SE O BUG MORREU) ===
def computar_dano_inimigo(monstro):
    """
    Paralisa o monstro e tira 1 de vida.
    Retorna True se a vida dele zerou (morreu), False se continua vivo.
    """
    monstro["stunado"] = True
    monstro["tempo_stun"] = 0.0  # Reseta o 1 segundo de paralisia
    monstro["vida"] -= 1
    
    if monstro["vida"] <= 0:
        return True # Avisa que morreu!
    return False # Ainda está vivo, apenas tomou o stun

def gerenciar_combate_bugs(lista_monstros, player_x, player_y, player_atual, ataque_x, ataque_y, atacando, invencivel, tempo_invencivel, vida_atual):
    novo_atacando = atacando
    nova_vida_player = vida_atual
    novo_invencivel = invencivel
    bugs_mortos = []

    # 1. PEGA A LARGURA REAL DO JOGADOR
    if player_atual == ataque_x or player_atual == ataque_y:
        largura_real_player = player_atual.width 
    else:
        largura_real_player = player_atual.width / 1 
        
    altura_real_player = player_atual.height

    # ÚNICO LOOP: Processa cada monstro apenas uma vez
    for m in lista_monstros:
        # FILTRO DE SEGURANÇA: Se for Cube, pula tudo abaixo
        if m.get("tipo") == "cube":
            continue

        # Agora é seguro acessar propriedades de Bug
        bug_sprite = m["atual"]
        bug_sprite.x = m["x"]
        bug_sprite.y = m["y"]
        
        largura_real_bug = bug_sprite.width 
        altura_real_bug = bug_sprite.height
        
        # -----------------------------------------------------------
        # HITBOX 1: ATAQUE DO JOGADOR
        # -----------------------------------------------------------
        # Usamos .get("stunado", False) para evitar KeyError
        if atacando and not m.get("stunado", False):
            if player_atual == ataque_x: # Direita
                alcance_ataque = (m["x"] < player_x + largura_real_player + 15 and
                                  m["x"] + largura_real_bug > player_x and
                                  m["y"] < player_y + altura_real_player and
                                  m["y"] + altura_real_bug > player_y)
            else: # Baixo/Outros
                alcance_ataque = (m["x"] < player_x + largura_real_player and
                                  m["x"] + largura_real_bug > player_x and
                                  m["y"] < player_y + altura_real_player + 15 and
                                  m["y"] + altura_real_bug > player_y)

            if alcance_ataque:
                m["stunado"] = True
                m["tempo_stun"] = 0.0
                m["vida"] -= 1
                novo_atacando = False 
                
                if m["vida"] <= 0:
                    bugs_mortos.append(m)

        # -----------------------------------------------------------
        # HITBOX 2: DANO NO JOGADOR
        # -----------------------------------------------------------
        if not novo_invencivel and not m.get("stunado", False):
            colisao_corpo_a_corpo = (player_x + 10 < m["x"] + largura_real_bug - 10 and
                                     player_x + largura_real_player - 10 > m["x"] + 10 and
                                     player_y + 10 < m["y"] + altura_real_bug - 10 and
                                     player_y + altura_real_player - 10 > m["y"] + 10)
            
            if colisao_corpo_a_corpo:
                nova_vida_player -= 1
                novo_invencivel = True

    # Remove da lista quem faleceu
    for morto in bugs_mortos:
        if morto in lista_monstros:
            lista_monstros.remove(morto)

    return novo_atacando, nova_vida_player, novo_invencivel