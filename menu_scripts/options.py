from Container import container
from pygame import event, QUIT, VIDEORESIZE, KEYDOWN, K_F11, K_ESCAPE, MOUSEBUTTONDOWN, Rect, time

from assets import back_image, checked_off_image, checked_image, music_image, sfx_image, textbox_image, yes_image
from assets import denied_sound, equipped_sound, no_image, reset_image

from window_scripts.resize import handle_resize, toggle_fullscreen, is_fullscreen, game_surface, render_to_screen, scale_mouse_pos
from data.data import data_options, save_data, data_achievements, data_shop, data_easy, data_normal, data_hard
from sys import exit

def options():

    #create button objects
    Back = container(0, 600, 250, 100, back_image)

    Music_Checked_off = container(10000, 400, 250, 100, checked_off_image)
    SFX_Checked_off = container(10000, 300, 250, 100, checked_off_image)

    Music_Checked = container(760, 400, 250, 100, checked_image)
    SFX_Checked = container(760, 300, 250, 100, checked_image)

    Music = container(500, 400, 250, 100, music_image)
    SFX = container(500, 300, 250, 100, sfx_image)
    Reset = container(500, 200, 250, 100, reset_image)
    Yes = container(450, 500, 150, 100, yes_image)
    No = container(700, 500, 150, 100, no_image)
    TextBox = container(450, 200, 400, 400, textbox_image)

    show_textbox = False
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

            #collision clicking buttons logic
            elif e.type == MOUSEBUTTONDOWN:
                mousex, mousey = scale_mouse_pos(*e.pos)

                #collision rectangles
                back_rect = Rect(Back.x, Back.y, Back.width, Back.height)

                music_checked_off_rect = Rect(Music_Checked_off.x, Music_Checked_off.y, Music_Checked_off.width, Music_Checked_off.height)
                music_checked_rect = Rect(Music_Checked.x, Music_Checked.y, Music_Checked.width, Music_Checked.height)

                sfx_checked_off_rect = Rect(SFX_Checked_off.x, SFX_Checked_off.y, SFX_Checked_off.width, SFX_Checked_off.height)
                sfx_checked_rect = Rect(SFX_Checked.x, SFX_Checked.y, SFX_Checked.width, SFX_Checked.height)

                reset_rect = Rect(Reset.x, Reset.y, Reset.width, Reset.height)
                yes_rect = Rect(Yes.x, Yes.y, Yes.width, Yes.height)
                no_rect = Rect(No.x, No.y, No.width, No.height)

                if reset_rect.collidepoint(mousex, mousey):
                    show_textbox = True

                #when reset not clicked
                if not show_textbox:

                    #go back
                    if back_rect.collidepoint(mousex, mousey):
                        save_data()
                        from menu_scripts.menus import start
                        return start()
                    
                    #check/uncheck
                    elif music_checked_rect.collidepoint(mousex, mousey):
                        if data_options['play_sfx'] == True:
                            denied_sound.play()
                        data_options['play_music'] = False
                        Music_Checked.x = 10000
                        Music_Checked_off.x = 760
                    elif music_checked_off_rect.collidepoint(mousex, mousey):
                        if data_options['play_sfx'] == True:
                            equipped_sound.play()
                        data_options['play_music'] = True
                        Music_Checked.x = 760
                        Music_Checked_off.x = 10000

                    elif sfx_checked_rect.collidepoint(mousex, mousey):
                        if data_options['play_sfx'] == True:
                            denied_sound.play()
                        data_options['play_sfx'] = False
                        SFX_Checked.x = 10000
                        SFX_Checked_off.x = 760
                    elif sfx_checked_off_rect.collidepoint(mousex, mousey):
                        data_options['play_sfx'] = True
                        if data_options['play_sfx'] == True:
                            equipped_sound.play()
                        SFX_Checked.x = 760
                        SFX_Checked_off.x = 10000

                #when reset clicked
                elif show_textbox:

                    #go back
                    if no_rect.collidepoint(mousex, mousey):
                        if data_options['play_sfx'] == True:
                            denied_sound.play()
                        show_textbox = False
                    
                    #reset all data
                    elif yes_rect.collidepoint(mousex, mousey):
                        if data_options['play_sfx'] == True:
                            equipped_sound.play()

                        data_shop['money'] = 0

                        data_shop['red_cap_equipped'] = False
                        data_shop['detective_hat_equipped'] = False
                        data_shop['top_hat_equipped'] = False
                        data_shop['cowboy_hat_equipped'] = False
                        data_shop['king_hat_equipped'] = False
                        data_shop['mexican_hat_equipped'] = False
                        data_shop['witch_hat_equipped'] = False
                        data_shop['party_hat_equipped'] = False

                        data_shop['red_cap_unlocked'] = False
                        data_shop['detective_hat_unlocked'] = False
                        data_shop['top_hat_unlocked'] = False
                        data_shop['cowboy_hat_unlocked'] = False
                        data_shop['king_hat_unlocked'] = False
                        data_shop['mexican_hat_unlocked'] = False
                        data_shop['witch_hat_unlocked'] = False
                        data_shop['party_hat_unlocked'] = False

                        data_shop['show_Cowboy_Hat_cost'] = True
                        data_shop['show_Detective_Hat_cost'] = True
                        data_shop['show_Top_Hat_cost'] = True
                        data_shop['show_Red_Cap_cost'] = True
                        data_shop['show_Party_Hat_cost'] = True
                        data_shop['show_Mexican_Hat_cost'] = True
                        data_shop['show_Witch_Hat_cost'] = True
                        data_shop['show_King_Hat_cost'] = True

                        data_shop['Time_Stop_equipped'] = False
                        data_shop['Skip_equipped'] = False
                        data_shop['Invincibility_equipped'] = False
                        data_shop['Shrink_Bird_equipped'] = False
                        data_shop['Shrink_Cactus_equipped'] = False

                        data_shop['Time_Stop_unlocked'] = False
                        data_shop['Skip_unlocked'] = False
                        data_shop['Invincibility_unlocked'] = False
                        data_shop['Shrink_Bird_unlocked'] = False
                        data_shop['Shrink_Cactus_unlocked'] = False

                        data_shop['show_Time_Stop_cost'] = True
                        data_shop['show_Skip_cost'] = True
                        data_shop['show_Invincibility_cost'] = True
                        data_shop['show_Shrink_Bird_cost'] = True
                        data_shop['show_Shrink_Cactus_cost'] = True

                        data_options['play_sfx'] = True
                        data_options['play_music'] = True
                        data_options['show_easy'] = False
                        data_options['show_normal'] = False
                        data_options['show_hard'] = False

                        data_easy['birds_dodged'] = 0
                        data_easy['fireballs_dodged'] = 0
                        data_easy['meters_up'] = 0

                        data_normal['birds_dodged'] = 0
                        data_normal['fireballs_dodged'] = 0
                        data_normal['meters_up'] = 0

                        data_hard['birds_dodged'] = 0
                        data_hard['fireballs_dodged'] = 0
                        data_hard['meters_up'] = 0

                        data_achievements['cactus_climber'] = False
                        data_achievements['catch_on_fire'] = False
                        data_achievements['climb_the_top'] = False
                        data_achievements['climb'] = False
                        data_achievements['dont_catch_on_fire'] = False
                        data_achievements['dont_get_hit'] = False
                        data_achievements['expert'] = False
                        data_achievements['first_steps'] = False
                        data_achievements['get_hit'] = False
                        data_achievements['hat_collector'] = False
                        data_achievements['the_true_cactus_climber'] = False
                        data_achievements['achievements_complete'] = 0
                        
                        data_achievements['achievement_1'] = True
                        data_achievements['achievement_2'] = True
                        data_achievements['achievement_3'] = True
                        data_achievements['achievement_4'] = True
                        data_achievements['achievement_5'] = True
                        data_achievements['achievement_6'] = True
                        data_achievements['achievement_7'] = True
                        data_achievements['achievement_8'] = True
                        data_achievements['achievement_9'] = True
                        data_achievements['achievement_10'] = True
                        data_achievements['achievement_11'] = True

                        show_textbox = False

        #position checks
        if data_options['play_music'] == False: 
            Music_Checked.x = 10000
            Music_Checked_off.x = 760
        elif data_options['play_music'] == True:
            Music_Checked.x = 760
            Music_Checked_off.x = 10000
    
        if data_options['play_sfx'] == False:
            SFX_Checked.x = 10000
            SFX_Checked_off.x = 760
        elif data_options['play_sfx'] == True:
            SFX_Checked.x = 760
            SFX_Checked_off.x = 10000

        #set background colour
        game_surface.fill((204, 102, 25))

        #render checks
        game_surface.blit(Back.image, (Back.x, Back.y))
        game_surface.blit(Music.image, (Music.x, Music.y))
        game_surface.blit(SFX.image, (SFX.x, SFX.y))
        game_surface.blit(Reset.image, (Reset.x, Reset.y))
        game_surface.blit(Music_Checked.image, (Music_Checked.x, Music_Checked.y))
        game_surface.blit(Music_Checked_off.image, (Music_Checked_off.x, Music_Checked_off.y))
        game_surface.blit(SFX_Checked.image, (SFX_Checked.x, SFX_Checked.y))
        game_surface.blit(SFX_Checked_off.image, (SFX_Checked_off.x, SFX_Checked_off.y))

        #render textbox
        if show_textbox == True:
            game_surface.blit(TextBox.image, (TextBox.x, TextBox.y))
            game_surface.blit(No.image, (No.x, No.y))
            game_surface.blit(Yes.image, (Yes.x, Yes.y))

        render_to_screen()