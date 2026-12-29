from Container import container
from pygame import event, QUIT, VIDEORESIZE, KEYDOWN, K_F11, K_ESCAPE, MOUSEBUTTONDOWN, Rect, time

from assets import back_image, cowboy_hat_image, detective_hat_image, top_hat_image, red_cap_image, party_hat_image, witch_hat_image, mexican_hat_image, king_hat_image, money_image, equip_image
from assets import unequip_image, buy_image, denied_sound, buy_sound, equipped_sound, medium_font, large_font, hat_collector_image, achievement_sound, bottom_cactus_image, flipped_player_image, powerup_shop_image
from assets import small_cowboy_hat_image, small_detective_hat_image, small_top_hat_image, small_flipped_red_cap_image, small_party_hat_image, small_mexican_hat_image, small_witch_hat_image, small_king_hat_image

from window_scripts.resize import handle_resize, toggle_fullscreen, is_fullscreen, game_surface, render_to_screen, scale_mouse_pos
from data.data import data_shop, data_options, save_data, data_achievements
from sys import exit

def hat_shop():

    GREEN = (64, 255, 25)

    #pre-render text
    Cowboy_Hat_cost_text = medium_font.render("100", 1, GREEN)
    Detective_Hat_cost_text = medium_font.render("250", 1, GREEN)
    Top_Hat_cost_text = medium_font.render("500", 1, GREEN)
    Red_Cap_cost_text = medium_font.render("1000", 1, GREEN)
    Party_Hat_cost_text = medium_font.render("100", 1, GREEN)
    Mexican_Hat_cost_text = medium_font.render("250", 1, GREEN)
    Witch_Hat_cost_text = medium_font.render("500", 1, GREEN)
    King_Hat_cost_text = medium_font.render("2000", 1, GREEN)

    #sound variables
    play_denied = True
    play_denied2 = True
    play_denied3 = True
    play_denied4 = True
    play_denied5 = True
    play_denied6 = True
    play_denied7 = True
    play_denied8 = True
    
    Back = container(0, 600, 250, 100, back_image)

    #hats
    Cowboy_Hat = container(50, 150, 100, 50, cowboy_hat_image)
    Detective_Hat = container(350, 150, 100, 50, detective_hat_image)
    Top_Hat = container(650, 150, 100, 50, top_hat_image)
    Red_Cap = container(950, 150, 100, 50, red_cap_image)
    Party_Hat = container(50, 300, 100, 50, party_hat_image)
    Witch_Hat = container(350, 300, 100, 50, witch_hat_image)
    Mexican_Hat = container(650, 300, 100, 50, mexican_hat_image)
    King_Hat = container(950, 300, 100, 50, king_hat_image)

    Money = container(0, 0, 250, 100, money_image)

    #achievement
    Hat_Collector = container(1280, 500, 250, 100, hat_collector_image)
    show_Hat_Collector = False

    #buttons
    PowerUp_Shop = container(460, 600, 250, 100, powerup_shop_image)

    Cowboy_Hat_Equip = container(10000, 200, 100, 50, equip_image)
    Detective_Hat_Equip = container(10000, 200, 100, 50, equip_image)
    Top_Hat_Equip = container(10000, 200, 100, 50, equip_image)
    Red_Cap_Equip = container(10000, 200, 100, 50, equip_image)
    Party_Hat_Equip = container(10000, 350, 100, 50, equip_image)
    Witch_Hat_Equip = container(10000, 350, 100, 50, equip_image)
    Mexican_Hat_Equip = container(10000, 350, 100, 50, equip_image)
    King_Hat_Equip = container(10000, 350, 100, 50, equip_image)

    Cowboy_Hat_Unequip = container(10000, 200, 100, 50, unequip_image)
    Detective_Hat_Unequip = container(10000, 200, 100, 50, unequip_image)
    Top_Hat_Unequip = container(10000, 200, 100, 50, unequip_image)
    Red_Cap_Unequip = container(10000, 200, 100, 50, unequip_image)
    Party_Hat_Unequip = container(10000, 350, 100, 50, unequip_image)
    Witch_Hat_Unequip = container(10000, 350, 100, 50, unequip_image)
    Mexican_Hat_Unequip = container(10000, 350, 100, 50, unequip_image)
    King_Hat_Unequip = container(10000, 350, 100, 50, unequip_image)

    Cowboy_Hat_Buy = container(50, 200, 100, 50, buy_image)
    Detective_Hat_Buy = container(350, 200, 100, 50, buy_image)
    Top_Hat_Buy = container(650, 200, 100, 50, buy_image)
    Red_Cap_Buy = container(950, 200, 100, 50, buy_image)
    Party_Hat_Buy = container(50, 350, 100, 50, buy_image)
    Witch_Hat_Buy = container(350, 350, 100, 50, buy_image)
    Mexican_Hat_Buy = container(650, 350, 100, 50, buy_image)
    King_Hat_Buy = container(950, 350, 100, 50, buy_image)

    #show equip instead of buy
    if data_shop['cowboy_hat_unlocked'] == True:
        Cowboy_Hat_Buy.x = 10000
        Cowboy_Hat_Equip.x = 50
    if data_shop['detective_hat_unlocked'] == True:
        Detective_Hat_Buy.x = 10000
        Detective_Hat_Equip.x = 350
    if data_shop['top_hat_unlocked'] == True:
        Top_Hat_Buy.x = 10000
        Top_Hat_Equip.x = 650
    if data_shop['red_cap_unlocked'] == True:
        Red_Cap_Buy.x = 10000
        Red_Cap_Equip.x = 950
    if data_shop['party_hat_unlocked'] == True:
        Party_Hat_Buy.x = 10000
        Party_Hat_Equip.x = 50
    if data_shop['witch_hat_unlocked'] == True:
        Witch_Hat_Buy.x = 10000
        Witch_Hat_Equip.x = 350
    if data_shop['mexican_hat_unlocked'] == True:
        Mexican_Hat_Buy.x = 10000
        Mexican_Hat_Equip.x = 650
    if data_shop['king_hat_unlocked'] == True:
        King_Hat_Buy.x = 10000
        King_Hat_Equip.x = 950

    #show unequip instead of equip
    if data_shop['cowboy_hat_equipped'] == True:
        Cowboy_Hat_Equip.x = 10000
        Cowboy_Hat_Unequip.x = 50
    if data_shop['detective_hat_equipped'] == True:
        Detective_Hat_Equip.x = 10000
        Detective_Hat_Unequip.x = 350
    if data_shop['top_hat_equipped'] == True:
        Top_Hat_Equip.x = 10000
        Top_Hat_Unequip.x = 650
    if data_shop['red_cap_equipped'] == True:
        Red_Cap_Equip.x = 10000
        Red_Cap_Unequip.x = 950
    if data_shop['party_hat_equipped'] == True:
        Party_Hat_Equip.x = 10000
        Party_Hat_Unequip.x = 50
    if data_shop['witch_hat_equipped'] == True:
        Witch_Hat_Equip.x = 10000
        Witch_Hat_Unequip.x = 350
    if data_shop['mexican_hat_equipped'] == True:
        Mexican_Hat_Equip.x = 10000
        Mexican_Hat_Unequip.x = 650
    if data_shop['king_hat_equipped'] == True:
        King_Hat_Equip.x = 10000
        King_Hat_Unequip.x = 950

    FPS = 60
    run = True
    clock = time.Clock()
    while run:  
        clock.tick(FPS)
        for e in event.get():
            if e.type == QUIT:
                save_data()
                exit()

            #resize window
            elif e.type == VIDEORESIZE:
                handle_resize(e.w, e.h)
            elif e.type == KEYDOWN:
                if e.key == K_F11:
                    toggle_fullscreen()
                elif e.key == K_ESCAPE and is_fullscreen:
                    toggle_fullscreen()

            #hat shop logic
            elif e.type == MOUSEBUTTONDOWN:
                mousex, mousey = scale_mouse_pos(*e.pos)

                #collision rectangles
                powerup_shop_rect = Rect(PowerUp_Shop.x, PowerUp_Shop.y, PowerUp_Shop.width, PowerUp_Shop.height)
                back_rect = Rect(Back.x, Back.y, Back.width, Back.height)
                Cowboy_Hat_equip_rect = Rect(Cowboy_Hat_Equip.x, Cowboy_Hat_Equip.y, Cowboy_Hat_Equip.width, Cowboy_Hat_Equip.height)
                Cowboy_Hat_unequip_rect = Rect(Cowboy_Hat_Unequip.x, Cowboy_Hat_Unequip.y, Cowboy_Hat_Unequip.width, Cowboy_Hat_Unequip.height)
                Detective_Hat_equip_rect = Rect(Detective_Hat_Equip.x, Detective_Hat_Equip.y, Detective_Hat_Equip.width, Detective_Hat_Equip.height)
                Detective_Hat_unequip_rect = Rect(Detective_Hat_Unequip.x, Detective_Hat_Unequip.y, Detective_Hat_Unequip.width, Detective_Hat_Unequip.height)
                Top_Hat_equip_rect = Rect(Top_Hat_Equip.x, Top_Hat_Equip.y, Top_Hat_Equip.width, Top_Hat_Equip.height)
                Top_Hat_unequip_rect = Rect(Top_Hat_Unequip.x, Top_Hat_Unequip.y, Top_Hat_Unequip.width, Top_Hat_Unequip.height)
                Red_Cap_equip_rect = Rect(Red_Cap_Equip.x, Red_Cap_Equip.y, Red_Cap_Equip.width, Red_Cap_Equip.height)
                Red_Cap_unequip_rect = Rect(Red_Cap_Unequip.x, Red_Cap_Unequip.y, Red_Cap_Unequip.width, Red_Cap_Unequip.height)
                Party_Hat_equip_rect = Rect(Party_Hat_Equip.x, Party_Hat_Equip.y, Party_Hat_Equip.width, Party_Hat_Equip.height)
                Party_Hat_unequip_rect = Rect(Party_Hat_Unequip.x, Party_Hat_Unequip.y, Party_Hat_Unequip.width, Party_Hat_Unequip.height)
                Witch_Hat_equip_rect = Rect(Witch_Hat_Equip.x, Witch_Hat_Equip.y, Witch_Hat_Equip.width, Witch_Hat_Equip.height)
                Witch_Hat_unequip_rect = Rect(Witch_Hat_Unequip.x, Witch_Hat_Unequip.y, Witch_Hat_Unequip.width, Witch_Hat_Unequip.height)
                Mexican_Hat_equip_rect = Rect(Mexican_Hat_Equip.x, Mexican_Hat_Equip.y, Mexican_Hat_Equip.width, Mexican_Hat_Equip.height)
                Mexican_Hat_unequip_rect = Rect(Mexican_Hat_Unequip.x, Mexican_Hat_Unequip.y, Mexican_Hat_Unequip.width, Mexican_Hat_Unequip.height)
                King_Hat_equip_rect = Rect(King_Hat_Equip.x, King_Hat_Equip.y, King_Hat_Equip.width, King_Hat_Equip.height)
                King_Hat_unequip_rect = Rect(King_Hat_Unequip.x, King_Hat_Unequip.y, King_Hat_Unequip.width, King_Hat_Unequip.height)

                Cowboy_Hat_buy_rect = Rect(Cowboy_Hat_Buy.x, Cowboy_Hat_Buy.y, Cowboy_Hat_Buy.width, Cowboy_Hat_Buy.height)
                Detective_Hat_buy_rect = Rect(Detective_Hat_Buy.x, Detective_Hat_Buy.y, Detective_Hat_Buy.width, Detective_Hat_Buy.height)
                Top_Hat_buy_rect = Rect(Top_Hat_Buy.x, Top_Hat_Buy.y, Top_Hat_Buy.width, Top_Hat_Buy.height)
                Red_Cap_buy_rect = Rect(Red_Cap_Buy.x, Red_Cap_Buy.y, Red_Cap_Buy.width, Red_Cap_Buy.height)
                Party_Hat_buy_rect = Rect(Party_Hat_Buy.x, Party_Hat_Buy.y, Party_Hat_Buy.width, Party_Hat_Buy.height)
                Witch_Hat_buy_rect = Rect(Witch_Hat_Buy.x, Witch_Hat_Buy.y, Witch_Hat_Buy.width, Witch_Hat_Buy.height)
                Mexican_Hat_buy_rect = Rect(Mexican_Hat_Buy.x, Mexican_Hat_Buy.y, Mexican_Hat_Buy.width, Mexican_Hat_Buy.height)
                King_Hat_buy_rect = Rect(King_Hat_Buy.x, King_Hat_Buy.y, King_Hat_Buy.width, King_Hat_Buy.height)

                #go back
                if back_rect.collidepoint(mousex, mousey):
                    save_data()
                    from menu_scripts.menus import start
                    return start()
                
                #go to powerup shop
                elif powerup_shop_rect.collidepoint(mousex, mousey):
                    save_data()
                    from menu_scripts.powerup_shop import powerup_shop
                    return powerup_shop()
                
                #buy
                elif Cowboy_Hat_buy_rect.collidepoint(mousex, mousey) and data_shop['money'] >= 100:
                    if data_options['play_sfx'] == True:
                        buy_sound.play()
                    data_shop['money'] -= 100
                    data_shop['show_Cowboy_Hat_cost'] = False
                    data_shop['cowboy_hat_unlocked'] = True
                    Cowboy_Hat_Buy.x = 10000
                    Cowboy_Hat_Equip.x = 50
                    play_denied = False
                elif Cowboy_Hat_buy_rect.collidepoint(mousex, mousey) and data_shop['money'] < 100 and play_denied == True:
                    if data_options['play_sfx'] == True:
                        denied_sound.play()

                elif Detective_Hat_buy_rect.collidepoint(mousex, mousey) and data_shop['money'] >= 250:
                    if data_options['play_sfx'] == True:
                        buy_sound.play()
                    data_shop['money'] -= 250
                    data_shop['show_Detective_Hat_cost'] = False
                    data_shop['detective_hat_unlocked'] = True
                    Detective_Hat_Buy.x = 10000
                    Detective_Hat_Equip.x = 350
                    play_denied2 = False
                elif Detective_Hat_buy_rect.collidepoint(mousex, mousey) and data_shop['money'] < 250 and play_denied2 == True:
                    if data_options['play_sfx'] == True:
                        denied_sound.play()

                elif Top_Hat_buy_rect.collidepoint(mousex, mousey) and data_shop['money'] >= 500:
                    if data_options['play_sfx'] == True:
                        buy_sound.play()
                    data_shop['money'] -= 500
                    data_shop['show_Top_Hat_cost'] = False
                    data_shop['top_hat_unlocked'] = True
                    Top_Hat_Buy.x = 10000
                    Top_Hat_Equip.x = 650
                    play_denied3 = False
                elif Top_Hat_buy_rect.collidepoint(mousex, mousey) and data_shop['money'] < 500 and play_denied3 == True:
                    if data_options['play_sfx'] == True:
                        denied_sound.play()

                elif Red_Cap_buy_rect.collidepoint(mousex, mousey) and data_shop['money'] >= 1000:
                    if data_options['play_sfx'] == True:
                        buy_sound.play()
                    data_shop['money'] -= 1000
                    data_shop['show_Red_Cap_cost'] = False
                    data_shop['red_cap_unlocked'] = True
                    Red_Cap_Buy.x = 10000
                    Red_Cap_Equip.x = 950
                    play_denied4 = False
                elif Red_Cap_buy_rect.collidepoint(mousex, mousey) and data_shop['money'] < 1000 and play_denied4 == True:
                    if data_options['play_sfx'] == True:
                        denied_sound.play()

                elif Party_Hat_buy_rect.collidepoint(mousex, mousey) and data_shop['money'] >= 100:
                    if data_options['play_sfx'] == True:
                        buy_sound.play()
                    data_shop['money'] -= 100
                    data_shop['show_Party_Hat_cost'] = False
                    data_shop['party_hat_unlocked'] = True
                    Party_Hat_Buy.x = 10000
                    Party_Hat_Equip.x = 50
                    play_denied5 = False
                elif Party_Hat_buy_rect.collidepoint(mousex, mousey) and data_shop['money'] < 100 and play_denied5 == True:
                    if data_options['play_sfx'] == True:
                        denied_sound.play()

                elif Witch_Hat_buy_rect.collidepoint(mousex, mousey) and data_shop['money'] >= 500:
                    if data_options['play_sfx'] == True:
                        buy_sound.play()
                    data_shop['money'] -= 500
                    data_shop['show_Witch_Hat_cost'] = False
                    data_shop['witch_hat_unlocked'] = True
                    Witch_Hat_Buy.x = 10000
                    Witch_Hat_Equip.x = 350
                    play_denied6 = False
                elif Witch_Hat_buy_rect.collidepoint(mousex, mousey) and data_shop['money'] < 500 and play_denied6 == True:
                    if data_options['play_sfx'] == True:
                        denied_sound.play()

                elif Mexican_Hat_buy_rect.collidepoint(mousex, mousey) and data_shop['money'] >= 250:
                    if data_options['play_sfx'] == True:
                        buy_sound.play()
                    data_shop['money'] -= 250
                    data_shop['show_Mexican_Hat_cost'] = False
                    data_shop['mexican_hat_unlocked'] = True
                    Mexican_Hat_Buy.x = 10000
                    Mexican_Hat_Equip.x = 650
                    play_denied7 = False
                elif Mexican_Hat_buy_rect.collidepoint(mousex, mousey) and data_shop['money'] < 250 and play_denied7 == True:
                    if data_options['play_sfx'] == True:
                        denied_sound.play()

                elif King_Hat_buy_rect.collidepoint(mousex, mousey) and data_shop['money'] >= 2000:
                    if data_options['play_sfx'] == True:
                        buy_sound.play()
                    data_shop['money'] -= 2000
                    data_shop['show_King_Hat_cost'] = False
                    data_shop['king_hat_unlocked'] = True
                    King_Hat_Buy.x = 10000
                    King_Hat_Equip.x = 950
                    play_denied8 = False
                elif King_Hat_buy_rect.collidepoint(mousex, mousey) and data_shop['money'] < 2000 and play_denied8 == True:
                    if data_options['play_sfx'] == True:
                        denied_sound.play()

                #equip/unequip
                elif Cowboy_Hat_equip_rect.collidepoint(mousex, mousey):
                    if data_options['play_sfx'] == True:
                        equipped_sound.play()
                    data_shop['cowboy_hat_equipped'] = True
                    Cowboy_Hat_Equip.x = 10000
                    Cowboy_Hat_Unequip.x = 50 
                elif Cowboy_Hat_unequip_rect.collidepoint(mousex, mousey):
                    if data_options['play_sfx'] == True:
                        denied_sound.play()
                    data_shop['cowboy_hat_equipped'] = False
                    Cowboy_Hat_Equip.x = 50
                    Cowboy_Hat_Unequip.x = 10000

                elif Detective_Hat_equip_rect.collidepoint(mousex, mousey):
                    if data_options['play_sfx'] == True:
                        equipped_sound.play()
                    data_shop['detective_hat_equipped'] = True
                    Detective_Hat_Equip.x = 10000
                    Detective_Hat_Unequip.x = 350
                elif Detective_Hat_unequip_rect.collidepoint(mousex, mousey):
                    if data_options['play_sfx'] == True:
                        denied_sound.play()
                    data_shop['detective_hat_equipped'] = False
                    Detective_Hat_Equip.x = 350
                    Detective_Hat_Unequip.x = 10000

                elif Top_Hat_equip_rect.collidepoint(mousex, mousey):
                    if data_options['play_sfx'] == True:
                        equipped_sound.play()
                    data_shop['top_hat_equipped'] = True
                    Top_Hat_Equip.x = 10000
                    Top_Hat_Unequip.x = 650
                elif Top_Hat_unequip_rect.collidepoint(mousex, mousey):
                    if data_options['play_sfx'] == True:
                        denied_sound.play()
                    data_shop['top_hat_equipped'] = False
                    Top_Hat_Equip.x = 650
                    Top_Hat_Unequip.x = 10000

                elif Red_Cap_equip_rect.collidepoint(mousex, mousey):
                    if data_options['play_sfx'] == True:
                        equipped_sound.play()
                    data_shop['red_cap_equipped'] = True
                    Red_Cap_Equip.x = 10000
                    Red_Cap_Unequip.x = 950
                elif Red_Cap_unequip_rect.collidepoint(mousex, mousey):
                    if data_options['play_sfx'] == True:
                        denied_sound.play()
                    data_shop['red_cap_equipped'] = False
                    Red_Cap_Equip.x = 950
                    Red_Cap_Unequip.x = 10000

                elif Party_Hat_equip_rect.collidepoint(mousex, mousey):
                    if data_options['play_sfx'] == True:
                        equipped_sound.play()
                    data_shop['party_hat_equipped'] = True
                    Party_Hat_Equip.x = 10000
                    Party_Hat_Unequip.x = 50 
                elif Party_Hat_unequip_rect.collidepoint(mousex, mousey):
                    if data_options['play_sfx'] == True:
                        denied_sound.play()
                    data_shop['party_hat_equipped'] = False
                    Party_Hat_Equip.x = 50
                    Party_Hat_Unequip.x = 10000

                elif Witch_Hat_equip_rect.collidepoint(mousex, mousey):
                    if data_options['play_sfx'] == True:
                        equipped_sound.play()
                    data_shop['witch_hat_equipped'] = True
                    Witch_Hat_Equip.x = 10000
                    Witch_Hat_Unequip.x = 350
                elif Witch_Hat_unequip_rect.collidepoint(mousex, mousey):
                    if data_options['play_sfx'] == True:
                        denied_sound.play()
                    data_shop['witch_hat_equipped'] = False
                    Witch_Hat_Equip.x = 350
                    Witch_Hat_Unequip.x = 10000

                elif Mexican_Hat_equip_rect.collidepoint(mousex, mousey):
                    if data_options['play_sfx'] == True:
                        equipped_sound.play()
                    data_shop['mexican_hat_equipped'] = True
                    Mexican_Hat_Equip.x = 10000
                    Mexican_Hat_Unequip.x = 650
                elif Mexican_Hat_unequip_rect.collidepoint(mousex, mousey):
                    if data_options['play_sfx'] == True:
                        denied_sound.play()
                    data_shop['mexican_hat_equipped'] = False
                    Mexican_Hat_Equip.x = 650
                    Mexican_Hat_Unequip.x = 10000

                elif King_Hat_equip_rect.collidepoint(mousex, mousey):
                    if data_options['play_sfx'] == True:
                        equipped_sound.play()
                    data_shop['king_hat_equipped'] = True
                    King_Hat_Equip.x = 10000
                    King_Hat_Unequip.x = 950
                elif King_Hat_unequip_rect.collidepoint(mousex, mousey):
                    if data_options['play_sfx'] == True:
                        denied_sound.play()
                    data_shop['king_hat_equipped'] = False
                    King_Hat_Equip.x = 950
                    King_Hat_Unequip.x = 10000

        money_text = large_font.render(f": {data_shop['money']}", 1, GREEN)
        
        #gain achievement
        if data_shop['red_cap_unlocked'] == True and data_shop['detective_hat_unlocked'] == True and data_shop['top_hat_unlocked'] == True and data_shop['cowboy_hat_unlocked'] == True and data_shop['party_hat_unlocked'] == True and data_shop['witch_hat_unlocked'] == True and data_shop['mexican_hat_unlocked'] == True and data_shop['king_hat_unlocked'] == True:
            if not data_achievements['hat_collector']:
                data_achievements['hat_collector'] = True
                if data_options['play_sfx'] == True:
                    achievement_sound.play()
                show_Hat_Collector = True

        #set background colour
        game_surface.fill((204, 102, 25))

        game_surface.blit(money_text, (250, 0))

        #render cost of the hat
        if data_shop['show_Cowboy_Hat_cost'] == True:
            game_surface.blit(Cowboy_Hat_cost_text, (75, 250))
        if data_shop['show_Detective_Hat_cost'] == True:
            game_surface.blit(Detective_Hat_cost_text, (375, 250))
        if data_shop['show_Top_Hat_cost'] == True:
            game_surface.blit(Top_Hat_cost_text, (675, 250))
        if data_shop['show_Red_Cap_cost'] == True:
            game_surface.blit(Red_Cap_cost_text, (965, 250))
        if data_shop['show_Party_Hat_cost'] == True:
            game_surface.blit(Party_Hat_cost_text, (75, 400))
        if data_shop['show_Mexican_Hat_cost'] == True:
            game_surface.blit(Mexican_Hat_cost_text, (675, 400))
        if data_shop['show_Witch_Hat_cost'] == True:
            game_surface.blit(Witch_Hat_cost_text, (375, 400))
        if data_shop['show_King_Hat_cost'] == True:
            game_surface.blit(King_Hat_cost_text, (965, 400))

        #render buttons and hats
        game_surface.blit(PowerUp_Shop.image, (PowerUp_Shop.x, PowerUp_Shop.y))
        game_surface.blit(Back.image, (Back.x, Back.y))
        game_surface.blit(Cowboy_Hat.image, (Cowboy_Hat.x, Cowboy_Hat.y))
        game_surface.blit(Detective_Hat.image, (Detective_Hat.x, Detective_Hat.y))
        game_surface.blit(Top_Hat.image, (Top_Hat.x, Top_Hat.y))
        game_surface.blit(Red_Cap.image, (Red_Cap.x, Red_Cap.y))
        game_surface.blit(Party_Hat.image, (Party_Hat.x, Party_Hat.y))
        game_surface.blit(Witch_Hat.image, (Witch_Hat.x, Witch_Hat.y))
        game_surface.blit(Mexican_Hat.image, (Mexican_Hat.x, Mexican_Hat.y))
        game_surface.blit(King_Hat.image, (King_Hat.x, King_Hat.y))
        game_surface.blit(Money.image, (Money.x, Money.y))

        game_surface.blit(Cowboy_Hat_Buy.image, (Cowboy_Hat_Buy.x, Cowboy_Hat_Buy.y))
        game_surface.blit(Detective_Hat_Buy.image, (Detective_Hat_Buy.x, Detective_Hat_Buy.y))
        game_surface.blit(Top_Hat_Buy.image, (Top_Hat_Buy.x, Top_Hat_Buy.y))
        game_surface.blit(Red_Cap_Buy.image, (Red_Cap_Buy.x, Red_Cap_Buy.y))
        game_surface.blit(Party_Hat_Buy.image, (Party_Hat_Buy.x, Party_Hat_Buy.y))
        game_surface.blit(Witch_Hat_Buy.image, (Witch_Hat_Buy.x, Witch_Hat_Buy.y))
        game_surface.blit(Mexican_Hat_Buy.image, (Mexican_Hat_Buy.x, Mexican_Hat_Buy.y))
        game_surface.blit(King_Hat_Buy.image, (King_Hat_Buy.x, King_Hat_Buy.y))

        game_surface.blit(Cowboy_Hat_Equip.image, (Cowboy_Hat_Equip.x, Cowboy_Hat_Equip.y))
        game_surface.blit(Detective_Hat_Equip.image, (Detective_Hat_Equip.x, Detective_Hat_Equip.y))
        game_surface.blit(Top_Hat_Equip.image, (Top_Hat_Equip.x, Top_Hat_Equip.y))
        game_surface.blit(Red_Cap_Equip.image, (Red_Cap_Equip.x, Red_Cap_Equip.y))
        game_surface.blit(Party_Hat_Equip.image, (Party_Hat_Equip.x, Party_Hat_Equip.y))
        game_surface.blit(Witch_Hat_Equip.image, (Witch_Hat_Equip.x, Witch_Hat_Equip.y))
        game_surface.blit(Mexican_Hat_Equip.image, (Mexican_Hat_Equip.x, Mexican_Hat_Equip.y))
        game_surface.blit(King_Hat_Equip.image, (King_Hat_Equip.x, King_Hat_Equip.y))

        game_surface.blit(Cowboy_Hat_Unequip.image, (Cowboy_Hat_Unequip.x, Cowboy_Hat_Unequip.y))
        game_surface.blit(Detective_Hat_Unequip.image, (Detective_Hat_Unequip.x, Detective_Hat_Unequip.y))
        game_surface.blit(Top_Hat_Unequip.image, (Top_Hat_Unequip.x, Top_Hat_Unequip.y))
        game_surface.blit(Red_Cap_Unequip.image, (Red_Cap_Unequip.x, Red_Cap_Unequip.y))
        game_surface.blit(Party_Hat_Unequip.image, (Party_Hat_Unequip.x, Party_Hat_Unequip.y))
        game_surface.blit(Witch_Hat_Unequip.image, (Witch_Hat_Unequip.x, Witch_Hat_Unequip.y))
        game_surface.blit(Mexican_Hat_Unequip.image, (Mexican_Hat_Unequip.x, Mexican_Hat_Unequip.y))
        game_surface.blit(King_Hat_Unequip.image, (King_Hat_Unequip.x, King_Hat_Unequip.y))

        #show preview of the hat in the shop
        game_surface.blit(bottom_cactus_image,(1135, -500))
        game_surface.blit(flipped_player_image, (1085, 300))
        
        if data_shop['cowboy_hat_equipped'] == True:
            game_surface.blit(small_cowboy_hat_image, (1080, 280))
        if data_shop['detective_hat_equipped'] == True:
            game_surface.blit(small_detective_hat_image, (1080, 280))
        if data_shop['top_hat_equipped'] == True:
            game_surface.blit(small_top_hat_image, (1080, 280))
        if data_shop['red_cap_equipped'] == True:
            game_surface.blit(small_flipped_red_cap_image, (1080, 280))
        if data_shop['party_hat_equipped'] == True:
            game_surface.blit(small_party_hat_image, (1080, 280))
        if data_shop['witch_hat_equipped'] == True:
            game_surface.blit(small_witch_hat_image, (1080, 280))
        if data_shop['mexican_hat_equipped'] == True:
            game_surface.blit(small_mexican_hat_image, (1080, 280))
        if data_shop['king_hat_equipped'] == True:
            game_surface.blit(small_king_hat_image, (1080, 280))

        #play achievement animation
        if show_Hat_Collector:
            if Hat_Collector.x > 1030:
                Hat_Collector.x -= 5
                game_surface.blit(Hat_Collector.image, (Hat_Collector.x, Hat_Collector.y))
            else:
                game_surface.blit(Hat_Collector.image, (1030, Hat_Collector.y))
                Hat_Collector.x -= 5
                if Hat_Collector.x < 500:
                    show_Hat_Collector = False
        
        render_to_screen()