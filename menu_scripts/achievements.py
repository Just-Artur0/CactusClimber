from Container import container
from pygame import event, QUIT, VIDEORESIZE, KEYDOWN, K_F11, K_ESCAPE, MOUSEBUTTONDOWN, Rect, time

from assets import back_image, first_steps_image, climb_the_top_image, cactus_climber_image, catch_on_fire_image, climb_image, dont_catch_on_fire_image, dont_get_hit_image, expert_image
from assets import get_hit_image, the_true_cactus_climber_image, hat_collector_image, checked_off_image, checked_image, large_font, medium_font

from window_scripts.resize import handle_resize, toggle_fullscreen, is_fullscreen, game_surface, render_to_screen, scale_mouse_pos
from data.data import data_achievements, save_data
from sys import exit

def achievements():

    #colours
    RED = (255, 0, 0)
    WHITE = (255, 255, 255)

    #create objects for images
    Back = container(0, 670, 100, 50, back_image)
    First_Steps = container(10, 100, 250, 100, first_steps_image)
    Checked_off = container(280, 100, 100, 100, checked_off_image)
    Checked = container(10760, 100, 100, 100, checked_image)
    Climb_The_Top = container(460, 100, 250, 100, climb_the_top_image)
    Checked_off1 = container(730, 100, 100, 100, checked_off_image)
    Checked1 = container(10760, 100, 100, 100, checked_image)
    Cactus_Climber = container(10, 400, 250, 100, cactus_climber_image)
    Checked_off2 = container(280, 400, 100, 100, checked_off_image)
    Checked2 = container(10760, 400, 100, 100, checked_image)
    Catch_On_Fire = container(910, 250, 250, 100, catch_on_fire_image)
    Checked_off3 = container(1180, 250, 100, 100, checked_off_image)
    Checked3 = container(10760, 250, 100, 100, checked_image)
    Climb = container(10, 250, 250, 100, climb_image)
    Checked_off4 = container(280, 250, 100, 100, checked_off_image)
    Checked4 = container(10760, 250, 100, 100, checked_image)
    Dont_Catch_On_Fire = container(910, 550, 250, 100, dont_catch_on_fire_image)
    Checked_off5 = container(1180, 550, 100, 100, checked_off_image)
    Checked5 = container(10760, 550, 100, 100, checked_image)
    Dont_Get_Hit = container(460, 550, 250, 100, dont_get_hit_image)
    Checked_off6 = container(730, 550, 100, 100, checked_off_image)
    Checked6 = container(10760, 550, 100, 100, checked_image)
    Expert = container(460, 250, 250, 100, expert_image)
    Checked_off7 = container(730, 250, 100, 100, checked_off_image)
    Checked7 = container(10760, 250, 100, 100, checked_image)
    Get_Hit = container(910, 400, 250, 100, get_hit_image)
    Checked_off8 = container(1180, 400, 100, 100, checked_off_image)
    Checked8 = container(10760, 400, 100, 100, checked_image)
    Hat_Collector = container(910, 100, 250, 100, hat_collector_image)
    Checked_off9 = container(1180, 100, 100, 100, checked_off_image)
    Checked9 = container(10760, 100, 100, 100, checked_image)
    The_True_Cactus_Climber = container(460, 400, 250, 100, the_true_cactus_climber_image)
    Checked_off10 = container(730, 400, 100, 100, checked_off_image)
    Checked10 = container(10760, 400, 100, 100, checked_image)

    #set position of checks and count amount of achievements completed
    if data_achievements['first_steps'] == True:
        if data_achievements['achievement_1'] == True:
            data_achievements['achievements_complete'] += 1
        Checked_off.x = 10760
        Checked.x = 280
        data_achievements['achievement_1'] = False
    if data_achievements['climb_the_top'] == True:
        if data_achievements['achievement_2'] == True:
            data_achievements['achievements_complete'] += 1
        Checked_off1.x = 10760
        Checked1.x = 730
        data_achievements['achievement_2'] = False
    if data_achievements['cactus_climber'] == True:
        if data_achievements['achievement_3'] == True:
            data_achievements['achievements_complete'] += 1
        Checked_off2.x = 10760
        Checked2.x = 280
        data_achievements['achievement_3'] = False
    if data_achievements['catch_on_fire'] == True:
        if data_achievements['achievement_4'] == True:
            data_achievements['achievements_complete'] += 1
        Checked_off3.x = 10760
        Checked3.x = 1180
        data_achievements['achievement_4'] = False
    if data_achievements['climb'] == True:
        if data_achievements['achievement_5'] == True:
            data_achievements['achievements_complete'] += 1
        Checked_off4.x = 10760
        Checked4.x = 280
        data_achievements['achievement_5'] = False
    if data_achievements['dont_catch_on_fire'] == True:
        if data_achievements['achievement_6'] == True:
            data_achievements['achievements_complete'] += 1
        Checked_off5.x = 10760
        Checked5.x = 1180
        data_achievements['achievement_6'] = False
    if data_achievements['dont_get_hit'] == True:
        if data_achievements['achievement_7'] == True:
            data_achievements['achievements_complete'] += 1
        Checked_off6.x = 10760
        Checked6.x = 730
        data_achievements['achievement_7'] = False
    if data_achievements['expert'] == True:
        if data_achievements['achievement_8'] == True:
            data_achievements['achievements_complete'] += 1
        Checked_off7.x = 10760
        Checked7.x = 730
        data_achievements['achievement_8'] = False
    if data_achievements['get_hit'] == True:
        if data_achievements['achievement_9'] == True:
            data_achievements['achievements_complete'] += 1
        Checked_off8.x = 10760
        Checked8.x = 1180
        data_achievements['achievement_9'] = False
    if data_achievements['hat_collector'] == True:
        if data_achievements['achievement_10'] == True:
            data_achievements['achievements_complete'] += 1
        Checked_off9.x = 10760
        Checked9.x = 1180
        data_achievements['achievement_10'] = False
    if data_achievements['the_true_cactus_climber'] == True:
        if data_achievements['achievement_11'] == True:
            data_achievements['achievements_complete'] += 1
        Checked_off10.x = 10760
        Checked10.x = 730
        data_achievements['achievement_11'] = False

    #pre-render text
    title_text = large_font.render("ACHIEVEMENTS", 1, RED)
    achievements_complete_text = medium_font.render(str(data_achievements['achievements_complete']) + "/11 Complete", 1, WHITE)
    
    FPS = 15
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

            #go back
            elif e.type == MOUSEBUTTONDOWN:
                mousex, mousey = scale_mouse_pos(*e.pos)
                back_rect = Rect(Back.x, Back.y, Back.width, Back.height)
                if back_rect.collidepoint(mousex, mousey):
                    save_data()
                    from menu_scripts.menus import start
                    return start()

        #set background colour
        game_surface.fill((204, 102, 25))

        #render images of achievements
        game_surface.blit(Back.image, (Back.x, Back.y))
        game_surface.blit(First_Steps.image, (First_Steps.x, First_Steps.y))
        game_surface.blit(Back.image, (Back.x, Back.y))
        game_surface.blit(Checked.image, (Checked.x, Checked.y))
        game_surface.blit(Checked_off.image, (Checked_off.x, Checked_off.y))
        game_surface.blit(Climb_The_Top.image, (Climb_The_Top.x, Climb_The_Top.y))
        game_surface.blit(Checked1.image, (Checked1.x, Checked1.y))
        game_surface.blit(Checked_off1.image, (Checked_off1.x, Checked_off1.y))
        game_surface.blit(Cactus_Climber.image, (Cactus_Climber.x, Cactus_Climber.y))
        game_surface.blit(Checked2.image, (Checked2.x, Checked2.y))
        game_surface.blit(Checked_off2.image, (Checked_off2.x, Checked_off2.y))
        game_surface.blit(Catch_On_Fire.image, (Catch_On_Fire.x, Catch_On_Fire.y))
        game_surface.blit(Checked3.image, (Checked3.x, Checked3.y))
        game_surface.blit(Checked_off3.image, (Checked_off3.x, Checked_off3.y))
        game_surface.blit(Climb.image, (Climb.x, Climb.y))
        game_surface.blit(Checked4.image, (Checked4.x, Checked4.y))
        game_surface.blit(Checked_off4.image, (Checked_off4.x, Checked_off4.y))
        game_surface.blit(Dont_Catch_On_Fire.image, (Dont_Catch_On_Fire.x, Dont_Catch_On_Fire.y))
        game_surface.blit(Checked5.image, (Checked5.x, Checked5.y))
        game_surface.blit(Checked_off5.image, (Checked_off5.x, Checked_off5.y))
        game_surface.blit(Dont_Get_Hit.image, (Dont_Get_Hit.x, Dont_Get_Hit.y))
        game_surface.blit(Checked6.image, (Checked6.x, Checked6.y))
        game_surface.blit(Checked_off6.image, (Checked_off6.x, Checked_off6.y))
        game_surface.blit(Expert.image, (Expert.x, Expert.y))
        game_surface.blit(Checked7.image, (Checked7.x, Checked7.y))
        game_surface.blit(Checked_off7.image, (Checked_off7.x, Checked_off7.y))
        game_surface.blit(Get_Hit.image, (Get_Hit.x, Get_Hit.y))
        game_surface.blit(Checked8.image, (Checked8.x, Checked8.y))
        game_surface.blit(Checked_off8.image, (Checked_off8.x, Checked_off8.y))
        game_surface.blit(Hat_Collector.image, (Hat_Collector.x, Hat_Collector.y))
        game_surface.blit(Checked9.image, (Checked9.x, Checked9.y))
        game_surface.blit(Checked_off9.image, (Checked_off9.x, Checked_off9.y))
        game_surface.blit(The_True_Cactus_Climber.image, (The_True_Cactus_Climber.x, The_True_Cactus_Climber.y))
        game_surface.blit(Checked10.image, (Checked10.x, Checked10.y))
        game_surface.blit(Checked_off10.image, (Checked_off10.x, Checked_off10.y))

        #render text
        game_surface.blit(title_text, (420, 0))
        game_surface.blit(achievements_complete_text, (0, 600))
        render_to_screen()