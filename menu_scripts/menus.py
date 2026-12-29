from pygame import time, event, Rect
from pygame.locals import QUIT, MOUSEBUTTONDOWN, K_F11, KEYDOWN, K_ESCAPE, VIDEORESIZE
from Container import container

from assets import money_image, back_image, easy_image, normal_image, hard_image, show_stats_image, hide_stats_image, large_font, medium_font, small_font, giant_font, play_image, options_image, shop_image
from assets import credits_image, quit_image, achievements_image

from window_scripts.resize import handle_resize, render_to_screen, scale_mouse_pos, toggle_fullscreen, is_fullscreen, game_surface
from data.data import data_easy, data_normal, data_hard, data_options, data_shop, save_data
from sys import exit

#the menu when you launch the game
def start():

    #create button objects
    Play = container(500, 150, 250, 100, play_image)
    Options = container(500, 260, 250, 100, options_image)
    Shop = container(500, 370, 250, 100, shop_image)
    Credits = container(500, 480, 250, 100, credits_image)
    Quit = container(500, 600, 250, 100, quit_image)
    Achievements = container(0, 50, 250, 100, achievements_image)

    #colour
    GREEN = (64, 255, 25)

    #pre-render text
    title_text = large_font.render("Cactus Climber", 1, GREEN) 
    version_text = medium_font.render("v1.4", 1, GREEN)        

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

            #button clicking
            elif e.type == MOUSEBUTTONDOWN:
                mousex, mousey = scale_mouse_pos(*e.pos)

                #collision rectangles
                play_rect = Rect(Play.x, Play.y, Play.width, Play.height)
                options_rect = Rect(Options.x, Options.y, Options.width, Options.height)
                shop_rect = Rect(Shop.x, Shop.y, Shop.width, Shop.height)
                credits_rect = Rect(Credits.x, Credits.y, Credits.width, Credits.height)
                quit_rect = Rect(Quit.x, Quit.y, Quit.width, Quit.height)
                achievements_rect = Rect(Achievements.x, Achievements.y, Achievements.width, Achievements.height)

                if play_rect.collidepoint(mousex, mousey):
                    return mainmenu()
                elif quit_rect.collidepoint(mousex, mousey):
                    exit()
                elif options_rect.collidepoint(mousex, mousey):
                    from menu_scripts.options import options
                    return options()
                elif shop_rect.collidepoint(mousex, mousey):
                    from menu_scripts.hat_shop import hat_shop
                    return hat_shop()
                elif achievements_rect.collidepoint(mousex, mousey):
                    from menu_scripts.achievements import achievements
                    return achievements()
                elif credits_rect.collidepoint(mousex, mousey):
                    from menu_scripts.credits import credits
                    return credits()

        #set background colour
        game_surface.fill((204, 102, 25))

        #render buttons + text
        game_surface.blit(Play.image, (Play.x, Play.y))
        game_surface.blit(Options.image, (Options.x, Options.y))
        game_surface.blit(Shop.image, (Shop.x, Shop.y))
        game_surface.blit(Credits.image, (Credits.x, Credits.y))
        game_surface.blit(Quit.image, (Quit.x, Quit.y))
        game_surface.blit(Achievements.image, (Achievements.x, Achievements.y))
        game_surface.blit(title_text, (400, 0))
        game_surface.blit(version_text, (0, 0))
            
        render_to_screen()

#menu where you pick the difficulty
def mainmenu():

    #create buttons
    Money = container(1030, 0, 250, 100, money_image)
    Back = container(0, 670, 100, 50, back_image)
    Easy = container(50, 300, 350, 200, easy_image)
    Normal = container(450, 300, 350, 200, normal_image)
    Hard = container(850, 300, 350, 200, hard_image)
    Easy_Stats = container(50, 500, 250, 50, show_stats_image)
    Normal_Stats = container(450, 500, 250, 50, show_stats_image)
    Hard_Stats = container(850, 500, 250, 50, show_stats_image)
    Easy_Hide_Stats = container(10050, 500, 250, 50, hide_stats_image)
    Normal_Hide_Stats = container(1450, 500, 250, 50, hide_stats_image)
    Hard_Hide_Stats = container(1850, 500, 250, 50, hide_stats_image)

    #hide/show stats
    if data_options['show_easy'] == True:
        Easy_Stats.x = 10000
        Easy_Hide_Stats.x = 50
    if data_options['show_normal'] == True:
        Normal_Stats.x = 10000
        Normal_Hide_Stats.x = 450
    if data_options['show_hard'] == True:
        Hard_Stats.x = 10000
        Hard_Hide_Stats.x = 850

    #colours
    GREEN = (64, 255, 25)
    WHITE = (255, 255, 255)

    #pre-render high score text
    full_meter_normal_text = small_font.render("(cactus is 117m)", 1, WHITE)
    total_fireballs_dodged_normal_text = small_font.render(f"Total Fireballs Dodged: {data_normal['fireballs_dodged']}", 1, WHITE)
    highest_meter_normal_text = small_font.render(f"Total Meters Climbed: {data_normal['meters_up']}", 1, WHITE)
    total_birds_dodged_normal_text = small_font.render(f"Total Birds Dodged: {data_normal['birds_dodged']}", 1, WHITE)

    full_meter_hard_text = small_font.render("(cactus is 217m)", 1, WHITE)
    total_fireballs_dodged_hard_text = small_font.render(f"Total Fireballs Dodged: {data_hard['fireballs_dodged']}", 1, WHITE)
    highest_meter_hard_text = small_font.render(f"Total Meters Climbed: {data_hard['meters_up']}", 1, WHITE)
    total_birds_dodged_hard_text = small_font.render(f"Total Birds Dodged: {data_hard['birds_dodged']}", 1, WHITE)

    full_meter_easy_text = small_font.render("(cactus is 57m)", 1, WHITE)
    total_fireballs_dodged_easy_text = small_font.render(f"Total Fireballs Dodged: {data_easy['fireballs_dodged']}", 1, WHITE)
    highest_meter_easy_text = small_font.render(f"Total Meters Climbed: {data_easy['meters_up']}", 1, WHITE)
    total_birds_dodged_easy_text = small_font.render(f"Total Birds Dodged: {data_easy['birds_dodged']}", 1, WHITE)

    title_text = giant_font.render("Cactus Climber", 1, GREEN) 
    version_text = medium_font.render("v1.4", 1, GREEN)
    money_text = large_font.render(f"{data_shop['money']} : ", 1, GREEN)

    FPS = 15
    run = True
    clock = time.Clock()
    while run:  
        clock.tick(FPS)
        for e in event.get():
            if e.type == QUIT:
                save_data()
                exit()

            #resize
            elif e.type == VIDEORESIZE:
                handle_resize(e.w, e.h)
            elif e.type == KEYDOWN:
                if e.key == K_F11:
                    toggle_fullscreen()
                elif e.key == K_ESCAPE and is_fullscreen:
                    toggle_fullscreen()

            elif e.type == MOUSEBUTTONDOWN:
                mousex, mousey = scale_mouse_pos(*e.pos)

                #create collision rectangles
                easy_rect = Rect(Easy.x, Easy.y, Easy.width, Easy.height)
                normal_rect = Rect(Normal.x, Normal.y, Normal.width, Normal.height)
                hard_rect = Rect(Hard.x, Hard.y, Hard.width, Hard.height)
                easy_stats_rect = Rect(Easy_Stats.x, Easy_Stats.y, Easy_Stats.width, Easy_Stats.height)
                normal_stats_rect = Rect(Normal_Stats.x, Normal_Stats.y, Normal_Stats.width, Normal_Stats.height)
                hard_stats_rect = Rect(Hard_Stats.x, Hard_Stats.y, Hard_Stats.width, Hard_Stats.height)
                easy_hide_stats_rect = Rect(Easy_Hide_Stats.x, Easy_Hide_Stats.y, Easy_Hide_Stats.width, Easy_Hide_Stats.height)
                normal_hide_stats_rect = Rect(Normal_Hide_Stats.x, Normal_Hide_Stats.y, Normal_Hide_Stats.width, Normal_Hide_Stats.height)
                hard_hide_stats_rect = Rect(Hard_Hide_Stats.x, Hard_Hide_Stats.y, Hard_Hide_Stats.width, Hard_Hide_Stats.height)
                back_rect = Rect(Back.x, Back.y, Back.width, Back.height)

                #clicking difficulty buttons logic collision
                if easy_rect.collidepoint(mousex, mousey):
                    save_data()
                    from pre_game import pregame
                    return pregame("easy")
                elif normal_rect.collidepoint(mousex, mousey):
                    save_data()
                    from pre_game import pregame
                    return pregame("normal")
                elif hard_rect.collidepoint(mousex, mousey):
                    save_data()
                    from pre_game import pregame
                    return pregame("hard")

                #show/hide stats
                elif easy_stats_rect.collidepoint(mousex, mousey):   
                    data_options['show_easy'] = True
                    Easy_Stats.x = 10000
                    Easy_Hide_Stats.x = 50
                elif easy_hide_stats_rect.collidepoint(mousex, mousey):
                    data_options['show_easy'] = False
                    Easy_Stats.x = 50
                    Easy_Hide_Stats.x = 10000

                elif normal_stats_rect.collidepoint(mousex, mousey):
                    data_options['show_normal'] = True
                    Normal_Stats.x = 10000
                    Normal_Hide_Stats.x = 450
                elif normal_hide_stats_rect.collidepoint(mousex, mousey):
                    data_options['show_normal'] = False
                    Normal_Stats.x = 450
                    Normal_Hide_Stats.x = 10000

                elif hard_stats_rect.collidepoint(mousex, mousey):
                    data_options['show_hard'] = True
                    Hard_Stats.x = 10000
                    Hard_Hide_Stats.x = 850
                elif hard_hide_stats_rect.collidepoint(mousex, mousey):
                    data_options['show_hard'] = False
                    Hard_Stats.x = 850
                    Hard_Hide_Stats.x = 1850

                #go back
                elif back_rect.collidepoint(mousex, mousey):
                    save_data()
                    return start()

        #set background colour
        game_surface.fill((204, 102, 25))

        #show/hide stats
        if data_options['show_easy'] == True:
            game_surface.blit(total_fireballs_dodged_easy_text, (50, 550))
            game_surface.blit(total_birds_dodged_easy_text, (50, 580))
            game_surface.blit(highest_meter_easy_text, (50, 610))
            game_surface.blit(full_meter_easy_text, (50, 640))
        if data_options['show_normal'] == True:
            game_surface.blit(total_fireballs_dodged_normal_text, (450, 550))
            game_surface.blit(total_birds_dodged_normal_text, (450, 580))
            game_surface.blit(highest_meter_normal_text, (450, 610))
            game_surface.blit(full_meter_normal_text, (450, 640))
        if data_options['show_hard'] == True:
            game_surface.blit(total_fireballs_dodged_hard_text, (850, 550))
            game_surface.blit(total_birds_dodged_hard_text, (850, 580))
            game_surface.blit(highest_meter_hard_text, (850, 610))
            game_surface.blit(full_meter_hard_text, (850, 640))

        #render buttons + text
        game_surface.blit(Easy.image, (Easy.x, Easy.y))
        game_surface.blit(Normal.image, (Normal.x, Normal.y))
        game_surface.blit(Hard.image, (Hard.x, Hard.y))
        game_surface.blit(Easy_Stats.image, (Easy_Stats.x, Easy_Stats.y))
        game_surface.blit(Normal_Stats.image, (Normal_Stats.x, Normal_Stats.y))
        game_surface.blit(Hard_Stats.image, (Hard_Stats.x, Hard_Stats.y))
        game_surface.blit(Easy_Hide_Stats.image, (Easy_Hide_Stats.x, Easy_Hide_Stats.y))
        game_surface.blit(Normal_Hide_Stats.image, (Normal_Hide_Stats.x, Normal_Hide_Stats.y))
        game_surface.blit(Hard_Hide_Stats.image, (Hard_Hide_Stats.x, Hard_Hide_Stats.y))
        game_surface.blit(Back.image, (Back.x, Back.y))
        game_surface.blit(title_text, (250, 90))
        game_surface.blit(version_text, (0, 0))
        game_surface.blit(money_text, ((game_surface.get_width() - money_text.get_width() - 225), 0))
        game_surface.blit(Money.image, (Money.x, Money.y))

        render_to_screen()