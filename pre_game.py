from Container import container
from pygame import event, QUIT, VIDEORESIZE, KEYDOWN, K_F11, K_ESCAPE, time, key, K_d, K_RIGHT

from assets import bottom_cactus_image, begin_player_image, medium_font, bg_image, cowboy_hat_image, detective_hat_image, top_hat_image
from assets import party_hat_image, witch_hat_image, mexican_hat_image, king_hat_image, small_flipped_red_cap_image

from window_scripts.resize import game_surface, is_fullscreen, handle_resize, toggle_fullscreen, render_to_screen
from data.data import data_shop
from window_scripts.vid import vid_preview
from sys import exit

def pregame(difficulty="easy"):

    #show hat on player at start
    Cowboy_Hat = container(175, 380, 40, 30, cowboy_hat_image)
    Detective_Hat = container(175, 380, 40, 30, detective_hat_image)
    Top_Hat = container(175, 375, 40, 30, top_hat_image)
    Red_Cap = container(180, 380, 40, 30, small_flipped_red_cap_image)
    Party_Hat = container(175, 380, 40, 30, party_hat_image)
    Witch_Hat = container(175, 375, 40, 30, witch_hat_image)
    Mexican_Hat = container(175, 380, 40, 30, mexican_hat_image)
    King_Hat = container(175, 380, 40, 30, king_hat_image)

    #colour
    BLUE = (0, 0, 255)

    #pre-render text
    begin_text = medium_font.render("Press D or Right key to Climb", 1, BLUE)

    FPS = 15
    run = True
    clock = time.Clock()
    while run:  
        clock.tick(FPS)
        for e in event.get():
            if e.type == QUIT:
                exit()

            #resize window
            elif e.type == VIDEORESIZE:
                handle_resize(e.w, e.h)
            elif e.type == KEYDOWN:
                if e.key == K_F11:
                    toggle_fullscreen()
                elif e.key == K_ESCAPE and is_fullscreen:
                    toggle_fullscreen()

        keys = key.get_pressed()
        if (keys[K_d]  or keys[K_RIGHT]) and difficulty == "easy":
            vid_preview("begin")
            from game import game
            return game("easy")
        elif (keys[K_d] or keys[K_RIGHT]) and difficulty == "normal":
            vid_preview("begin")
            from game import game
            return game("normal")
        elif (keys[K_d] or keys[K_RIGHT]) and difficulty == "hard":
            vid_preview("begin")
            from game import game
            return game("hard")
        
        #set background colour
        game_surface.fill((204, 102, 0))

        game_surface.blit(bottom_cactus_image, (640, -500))
        game_surface.blit(bg_image, (0, 0))
        game_surface.blit(begin_player_image, (150, 400))
        game_surface.blit(begin_text, (485, 600))

        #render hat
        if data_shop['cowboy_hat_equipped'] == True:
            game_surface.blit(Cowboy_Hat.image, (Cowboy_Hat.x, Cowboy_Hat.y))
        if data_shop['detective_hat_equipped'] == True:
            game_surface.blit(Detective_Hat.image, (Detective_Hat.x, Detective_Hat.y))
        if data_shop['top_hat_equipped'] == True:
            game_surface.blit(Top_Hat.image, (Top_Hat.x, Top_Hat.y))
        if data_shop['red_cap_equipped'] == True:
            game_surface.blit(Red_Cap.image, (Red_Cap.x, Red_Cap.y))
        if data_shop['party_hat_equipped'] == True:
            game_surface.blit(Party_Hat.image, (Party_Hat.x, Party_Hat.y))
        if data_shop['witch_hat_equipped'] == True:
            game_surface.blit(Witch_Hat.image, (Witch_Hat.x, Witch_Hat.y))
        if data_shop['mexican_hat_equipped'] == True:
            game_surface.blit(Mexican_Hat.image, (Mexican_Hat.x, Mexican_Hat.y))
        if data_shop['king_hat_equipped'] == True:
            game_surface.blit(King_Hat.image, (King_Hat.x, King_Hat.y))

        render_to_screen()