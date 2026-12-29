from Container import container
from pygame import event, QUIT, VIDEORESIZE, KEYDOWN, K_F11, K_ESCAPE, MOUSEBUTTONDOWN, Rect, time

from assets import money_image, equip_image, unequip_image, buy_image, denied_sound, buy_sound, equipped_sound, medium_font, large_font, time_stop_image
from assets import hat_shop_image, back_image, small_font, shrink_bird_image, shrink_cactus_image, skip_image, invincibility_image

from window_scripts.resize import handle_resize, toggle_fullscreen, is_fullscreen, game_surface, render_to_screen, scale_mouse_pos
from data.data import data_shop, data_options, save_data
from sys import exit

def powerup_shop():

    #colour
    GREEN = (64, 255, 25)

    #pre-render text
    Time_Stop_cost_text = medium_font.render("500", 1, GREEN)
    Skip_cost_text = medium_font.render("100", 1, GREEN)
    Invincibility_cost_text = medium_font.render("1000", 1, GREEN)
    Shrink_Bird_cost_text = medium_font.render("250", 1, GREEN)
    Shrink_Cactus_cost_text = medium_font.render("1000", 1, GREEN)
    Invincibility_Use_text1 = small_font.render("Use UP and DOWN keys", 1, GREEN)
    Invincibility_Use_text2 = small_font.render("to Control the Shield", 1, GREEN)

    #sound variables
    play_denied = True
    play_denied2 = True
    play_denied3 = True
    play_denied4 = True
    play_denied5 = True

    #power-ups
    Time_Stop = container(400, 200, 200, 100, time_stop_image)
    Skip = container(100, 200, 200, 100, skip_image)
    Invincibility = container(700, 200, 200, 100, invincibility_image)
    Shrink_Bird = container(100, 400, 200, 100, shrink_bird_image)
    Shrink_Cactus = container(400, 400, 200, 100, shrink_cactus_image)

    Back = container(0, 600, 250, 100, back_image)
    Hat_Shop = container(460, 600, 250, 100, hat_shop_image)
    Money = container(0, 0, 250, 100, money_image)

    #buttons
    Time_Stop_Equip = container(10000, 300, 100, 50, equip_image)
    Skip_Equip = container(10000, 300, 100, 50, equip_image)
    Invincibility_Equip = container(10000, 300, 100, 50, equip_image)
    Shrink_Bird_Equip = container(10000, 500, 100, 50, equip_image)
    Shrink_Cactus_Equip = container(10000, 500, 100, 50, equip_image)

    Time_Stop_Unequip = container(10000, 300, 100, 50, unequip_image)
    Skip_Unequip = container(10000, 300, 100, 50, unequip_image)
    Invincibility_Unequip = container(10000, 300, 100, 50, unequip_image)
    Shrink_Bird_Unequip = container(10000, 500, 100, 50, unequip_image)
    Shrink_Cactus_Unequip = container(10000, 500, 100, 50, unequip_image)

    Time_Stop_Buy = container(450, 300, 100, 50, buy_image)
    Skip_Buy = container(150, 300, 100, 50, buy_image)
    Invincibility_Buy = container(750, 300, 100, 50, buy_image)
    Shrink_Bird_Buy = container(150, 500, 100, 50, buy_image)
    Shrink_Cactus_Buy = container(450, 500, 100, 50, buy_image)

    #show equip instead of buy
    if data_shop['Time_Stop_unlocked'] == True:
        Time_Stop_Buy.x = 10000
        Time_Stop_Equip.x = 450
    if data_shop['Skip_unlocked'] == True:
        Skip_Buy.x = 10000
        Skip_Equip.x = 150
    if data_shop['Invincibility_unlocked'] == True:
        Invincibility_Buy.x = 10000
        Invincibility_Equip.x = 750
    if data_shop['Shrink_Bird_unlocked'] == True:
        Shrink_Bird_Buy.x = 10000
        Shrink_Bird_Equip.x = 150
    if data_shop['Shrink_Cactus_unlocked'] == True:
        Shrink_Cactus_Buy.x = 10000
        Shrink_Cactus_Equip.x = 450

    #show unequip instead of equip
    if data_shop['Time_Stop_equipped'] == True:
        Time_Stop_Equip.x = 10000
        Time_Stop_Unequip.x = 450
    if data_shop['Skip_equipped'] == True:
        Skip_Equip.x = 10000
        Skip_Unequip.x = 150
    if data_shop['Invincibility_equipped'] == True:
        Invincibility_Equip.x = 10000
        Invincibility_Unequip.x = 750
    if data_shop['Shrink_Bird_equipped'] == True:
        Shrink_Bird_Equip.x = 10000
        Shrink_Bird_Unequip.x = 150
    if data_shop['Shrink_Cactus_equipped'] == True:
        Shrink_Cactus_Equip.x = 10000
        Shrink_Cactus_Unequip.x = 450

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

            #powerup shop logic
            elif e.type == MOUSEBUTTONDOWN:
                mousex, mousey = scale_mouse_pos(*e.pos)

                #collision rectangles
                hat_shop_rect = Rect(Hat_Shop.x, Hat_Shop.y, Hat_Shop.width, Hat_Shop.height)
                back_rect = Rect(Back.x, Back.y, Back.width, Back.height)
                Time_Stop_equip_rect = Rect(Time_Stop_Equip.x, Time_Stop_Equip.y, Time_Stop_Equip.width, Time_Stop_Equip.height)
                Time_Stop_unequip_rect = Rect(Time_Stop_Unequip.x, Time_Stop_Unequip.y, Time_Stop_Unequip.width, Time_Stop_Unequip.height)
                Skip_equip_rect = Rect(Skip_Equip.x, Skip_Equip.y, Skip_Equip.width, Skip_Equip.height)
                Skip_unequip_rect = Rect(Skip_Unequip.x, Skip_Unequip.y, Skip_Unequip.width, Skip_Unequip.height)
                Invincibility_equip_rect = Rect(Invincibility_Equip.x, Invincibility_Equip.y, Invincibility_Equip.width, Invincibility_Equip.height)
                Invincibility_unequip_rect = Rect(Invincibility_Unequip.x, Invincibility_Unequip.y, Invincibility_Unequip.width, Invincibility_Unequip.height)
                Shrink_Bird_equip_rect = Rect(Shrink_Bird_Equip.x, Shrink_Bird_Equip.y, Shrink_Bird_Equip.width, Shrink_Bird_Equip.height)
                Shrink_Bird_unequip_rect = Rect(Shrink_Bird_Unequip.x, Shrink_Bird_Unequip.y, Shrink_Bird_Unequip.width, Shrink_Bird_Unequip.height)
                Shrink_Cactus_equip_rect = Rect(Shrink_Cactus_Equip.x, Shrink_Cactus_Equip.y, Shrink_Cactus_Equip.width, Shrink_Cactus_Equip.height)
                Shrink_Cactus_unequip_rect = Rect(Shrink_Cactus_Unequip.x, Shrink_Cactus_Unequip.y, Shrink_Cactus_Unequip.width, Shrink_Cactus_Unequip.height)

                Time_Stop_buy_rect = Rect(Time_Stop_Buy.x, Time_Stop_Buy.y, Time_Stop_Buy.width, Time_Stop_Buy.height)
                Skip_buy_rect = Rect(Skip_Buy.x, Skip_Buy.y, Skip_Buy.width, Skip_Buy.height)
                Invincibility_buy_rect = Rect(Invincibility_Buy.x, Invincibility_Buy.y, Invincibility_Buy.width, Invincibility_Buy.height)
                Shrink_Bird_buy_rect = Rect(Shrink_Bird_Buy.x, Shrink_Bird_Buy.y, Shrink_Bird_Buy.width, Shrink_Bird_Buy.height)
                Shrink_Cactus_buy_rect = Rect(Shrink_Cactus_Buy.x, Shrink_Cactus_Buy.y, Shrink_Cactus_Buy.width, Shrink_Cactus_Buy.height)

                #go back to start menu
                if back_rect.collidepoint(mousex, mousey):
                    save_data()
                    from menu_scripts.menus import start
                    return start()
                
                #go back to hat shop
                elif hat_shop_rect.collidepoint(mousex, mousey):
                    save_data()
                    from menu_scripts.hat_shop import hat_shop
                    return hat_shop()

                #buy
                elif Time_Stop_buy_rect.collidepoint(mousex, mousey) and data_shop['money'] >= 500:
                    if data_options['play_sfx'] == True:
                        buy_sound.play()
                    data_shop['money'] -= 500
                    data_shop['show_Time_Stop_cost'] = False
                    data_shop['Time_Stop_unlocked'] = True
                    Time_Stop_Buy.x = 10000
                    Time_Stop_Equip.x = 450
                    play_denied = False
                elif Time_Stop_buy_rect.collidepoint(mousex, mousey) and data_shop['money'] < 500 and play_denied == True:
                    if data_options['play_sfx'] == True:
                        denied_sound.play()

                elif Skip_buy_rect.collidepoint(mousex, mousey) and data_shop['money'] >= 100:
                    if data_options['play_sfx'] == True:
                        buy_sound.play()
                    data_shop['money'] -= 100
                    data_shop['show_Skip_cost'] = False
                    data_shop['Skip_unlocked'] = True
                    Skip_Buy.x = 10000
                    Skip_Equip.x = 150
                    play_denied2 = False
                elif Skip_buy_rect.collidepoint(mousex, mousey) and data_shop['money'] < 100 and play_denied2 == True:
                    if data_options['play_sfx'] == True:
                        denied_sound.play()

                elif Invincibility_buy_rect.collidepoint(mousex, mousey) and data_shop['money'] >= 1000:
                    if data_options['play_sfx'] == True:
                        buy_sound.play()
                    data_shop['money'] -= 1000
                    data_shop['show_Invincibility_cost'] = False
                    data_shop['Invincibility_unlocked'] = True
                    Invincibility_Buy.x = 10000
                    Invincibility_Equip.x = 750
                    play_denied3 = False
                elif Invincibility_buy_rect.collidepoint(mousex, mousey) and data_shop['money'] < 1000 and play_denied3 == True:
                    if data_options['play_sfx'] == True:
                        denied_sound.play()

                elif Shrink_Bird_buy_rect.collidepoint(mousex, mousey) and data_shop['money'] >= 250:
                    if data_options['play_sfx'] == True:
                        buy_sound.play()
                    data_shop['money'] -= 250
                    data_shop['show_Shrink_Bird_cost'] = False
                    data_shop['Shrink_Bird_unlocked'] = True
                    Shrink_Bird_Buy.x = 10000
                    Shrink_Bird_Equip.x = 150
                    play_denied4 = False
                elif Shrink_Bird_buy_rect.collidepoint(mousex, mousey) and data_shop['money'] < 250 and play_denied4 == True:
                    if data_options['play_sfx'] == True:
                        denied_sound.play()

                elif Shrink_Cactus_buy_rect.collidepoint(mousex, mousey) and data_shop['money'] >= 1000:
                    if data_options['play_sfx'] == True:
                        buy_sound.play()
                    data_shop['money'] -= 1000
                    data_shop['show_Shrink_Cactus_cost'] = False
                    data_shop['Shrink_Cactus_unlocked'] = True
                    Shrink_Cactus_Buy.x = 10000
                    Shrink_Cactus_Equip.x = 450
                    play_denied5 = False
                elif Shrink_Cactus_buy_rect.collidepoint(mousex, mousey) and data_shop['money'] < 1000 and play_denied5 == True:
                    if data_options['play_sfx'] == True:
                        denied_sound.play()

                #equip/unequip
                elif Time_Stop_equip_rect.collidepoint(mousex, mousey):
                    if data_options['play_sfx'] == True:
                        equipped_sound.play()
                    data_shop['Time_Stop_equipped'] = True
                    Time_Stop_Equip.x = 10000
                    Time_Stop_Unequip.x = 450 
                elif Time_Stop_unequip_rect.collidepoint(mousex, mousey):
                    if data_options['play_sfx'] == True:
                        denied_sound.play()
                    data_shop['Time_Stop_equipped'] = False
                    Time_Stop_Equip.x = 450
                    Time_Stop_Unequip.x = 10000

                elif Skip_equip_rect.collidepoint(mousex, mousey):
                    if data_options['play_sfx'] == True:
                        equipped_sound.play()
                    data_shop['Skip_equipped'] = True
                    Skip_Equip.x = 10000
                    Skip_Unequip.x = 150
                elif Skip_unequip_rect.collidepoint(mousex, mousey):
                    if data_options['play_sfx'] == True:
                        denied_sound.play()
                    data_shop['Skip_equipped'] = False
                    Skip_Equip.x = 150
                    Skip_Unequip.x = 10000

                elif Invincibility_equip_rect.collidepoint(mousex, mousey):
                    if data_options['play_sfx'] == True:
                        equipped_sound.play()
                    data_shop['Invincibility_equipped'] = True
                    Invincibility_Equip.x = 10000
                    Invincibility_Unequip.x = 750
                elif Invincibility_unequip_rect.collidepoint(mousex, mousey):
                    if data_options['play_sfx'] == True:
                        denied_sound.play()
                    data_shop['Invincibility_equipped'] = False
                    Invincibility_Equip.x = 750
                    Invincibility_Unequip.x = 10000

                elif Shrink_Bird_equip_rect.collidepoint(mousex, mousey):
                    if data_options['play_sfx'] == True:
                        equipped_sound.play()
                    data_shop['Shrink_Bird_equipped'] = True
                    Shrink_Bird_Equip.x = 10000
                    Shrink_Bird_Unequip.x = 150
                elif Shrink_Bird_unequip_rect.collidepoint(mousex, mousey):
                    if data_options['play_sfx'] == True:
                        denied_sound.play()
                    data_shop['Shrink_Bird_equipped'] = False
                    Shrink_Bird_Equip.x = 150
                    Shrink_Bird_Unequip.x = 10000

                elif Shrink_Cactus_equip_rect.collidepoint(mousex, mousey):
                    if data_options['play_sfx'] == True:
                        equipped_sound.play()
                    data_shop['Shrink_Cactus_equipped'] = True
                    Shrink_Cactus_Equip.x = 10000
                    Shrink_Cactus_Unequip.x = 450 
                elif Shrink_Cactus_unequip_rect.collidepoint(mousex, mousey):
                    if data_options['play_sfx'] == True:
                        denied_sound.play()
                    data_shop['Shrink_Cactus_equipped'] = False
                    Shrink_Cactus_Equip.x = 450
                    Shrink_Cactus_Unequip.x = 10000
        
        #set background colour
        game_surface.fill((204, 102, 25))

        money_text = large_font.render(f": {data_shop['money']}", 1, GREEN)
        game_surface.blit(money_text, (250, 0))

        #render cost of the powerup
        if data_shop['show_Time_Stop_cost'] == True:
            game_surface.blit(Time_Stop_cost_text, (475, 350))
        if data_shop['show_Skip_cost'] == True:
            game_surface.blit(Skip_cost_text, (175, 350))
        if data_shop['show_Invincibility_cost'] == True:
            game_surface.blit(Invincibility_cost_text, (775, 350))
        if data_shop['show_Shrink_Bird_cost'] == True:
            game_surface.blit(Shrink_Bird_cost_text, (175, 550))
        if data_shop['show_Shrink_Cactus_cost'] == True:
            game_surface.blit(Shrink_Cactus_cost_text, (475, 550))

        game_surface.blit(Invincibility_Use_text1, (715, 160))
        game_surface.blit(Invincibility_Use_text2, (725, 180))

        #render buttons and hats
        game_surface.blit(Hat_Shop.image, (Hat_Shop.x, Hat_Shop.y))
        game_surface.blit(Back.image, (Back.x, Back.y))
        game_surface.blit(Time_Stop.image, (Time_Stop.x, Time_Stop.y))
        game_surface.blit(Skip.image, (Skip.x, Skip.y))
        game_surface.blit(Invincibility.image, (Invincibility.x, Invincibility.y))
        game_surface.blit(Shrink_Bird.image, (Shrink_Bird.x, Shrink_Bird.y))
        game_surface.blit(Shrink_Cactus.image, (Shrink_Cactus.x, Shrink_Cactus.y))
        game_surface.blit(Money.image, (Money.x, Money.y))

        game_surface.blit(Time_Stop_Buy.image, (Time_Stop_Buy.x, Time_Stop_Buy.y))
        game_surface.blit(Skip_Buy.image, (Skip_Buy.x, Skip_Buy.y))
        game_surface.blit(Invincibility_Buy.image, (Invincibility_Buy.x, Invincibility_Buy.y))
        game_surface.blit(Shrink_Bird_Buy.image, (Shrink_Bird_Buy.x, Shrink_Bird_Buy.y))
        game_surface.blit(Shrink_Cactus_Buy.image, (Shrink_Cactus_Buy.x, Shrink_Cactus_Buy.y))
        
        game_surface.blit(Time_Stop_Equip.image, (Time_Stop_Equip.x, Time_Stop_Equip.y))
        game_surface.blit(Skip_Equip.image, (Skip_Equip.x, Skip_Equip.y))
        game_surface.blit(Invincibility_Equip.image, (Invincibility_Equip.x, Invincibility_Equip.y))
        game_surface.blit(Shrink_Bird_Equip.image, (Shrink_Bird_Equip.x, Shrink_Bird_Equip.y))
        game_surface.blit(Shrink_Cactus_Equip.image, (Shrink_Cactus_Equip.x, Shrink_Cactus_Equip.y))
        
        game_surface.blit(Time_Stop_Unequip.image, (Time_Stop_Unequip.x, Time_Stop_Unequip.y))
        game_surface.blit(Skip_Unequip.image, (Skip_Unequip.x, Skip_Unequip.y))
        game_surface.blit(Invincibility_Unequip.image, (Invincibility_Unequip.x, Invincibility_Unequip.y))
        game_surface.blit(Shrink_Bird_Unequip.image, (Shrink_Bird_Unequip.x, Shrink_Bird_Unequip.y))
        game_surface.blit(Shrink_Cactus_Unequip.image, (Shrink_Cactus_Unequip.x, Shrink_Cactus_Unequip.y))

        render_to_screen()