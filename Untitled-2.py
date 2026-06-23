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
            situacao_jogo = vitoria 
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