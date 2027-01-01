from assets import bottom_cactus_image, mid_cactus_image, top_cactus_image, bg_image, fireball_image, bird_image, dodge_music, fire_sound, bird_sound, maintheme, money_image, small_font, medium_font, large_font
from assets import cowboy_hat_image, detective_hat_image, top_hat_image, red_cap_image, party_hat_image, witch_hat_image, mexican_hat_image, king_hat_image, first_steps_image, the_true_cactus_climber_image
from assets import climb_the_top_image, cactus_climber_image, climb_image, dont_catch_on_fire_image, dont_get_hit_image, expert_image, achievement_sound, player_image, flipped_player_image, small_red_cap_image
from assets import time_stop_image, skip_image, invincibility_image, shrink_bird_image, shrink_cactus_image, small_bird_image, small_flipped_red_cap_image, shield_image, rotated_shield_image, freeze_music

from window_scripts.resize import game_surface, is_fullscreen, handle_resize, toggle_fullscreen, render_to_screen, scale_mouse_pos
from data.data import data_easy, data_normal, data_hard, data_options, data_shop, data_achievements, save_data
from Container import container

from pygame import event, QUIT, VIDEORESIZE, KEYDOWN, K_F11, K_ESCAPE, time, key, Rect, K_a, K_d, K_LEFT, K_RIGHT, mixer, MOUSEBUTTONDOWN, K_s, K_w, K_UP, K_DOWN, draw
from random import choice, randint
from window_scripts.vid import vid_preview
from sys import exit

def game(difficulty="easy"):

    maintheme_channel = mixer.Channel(3)
    achievement_channel = mixer.Channel(4)
    freeze_channel = mixer.Channel(5)
    
    #play the main theme music
    if data_options['play_music'] == True:
        maintheme_channel.play(maintheme, -1)

    #Score variables
    fireballs_dodged = 0
    meters_up = 0
    birds_dodged = 0

    #Colours
    RED = (255, 0, 0)
    BLUE = (0, 0, 255)
    WHITE = (255, 255, 255)
    GREEN = (0, 255, 0)
    LIGHT_GREEN = (64, 255, 25)

    BAR_WIDTH = 230
    BAR_HEIGHT = 20

    #pre-render text
    score_text = medium_font.render("Scores", 1, RED)
    down_text = medium_font.render("Press A or Left key to Go Back Down", 1, BLUE)
    win_text = medium_font.render("Congratulations!", 1, RED)
    win1_text = medium_font.render("You Reached the Top!", 1, BLUE)
    #red for fireball and white for bird
    dodge_text_red = small_font.render("dodge!", 1, RED)
    dodge_text = small_font.render("dodge!", 1, WHITE)

    move = True
    
    #Objects
    player_obj = container(590, 300, 50, 100, flipped_player_image)
    bird = container(0, 720, 100, 100, bird_image)
    fireball = container(760, player_obj.y - 1000, 25, 25, fireball_image)
    Shield = container(player_obj.x - 25, player_obj.y - 50, 100, 50, shield_image)

    #hats
    Cowboy_Hat = container(0, 0, 40, 30, cowboy_hat_image)
    Detective_Hat = container(0, 0, 40, 30, detective_hat_image)
    Top_Hat = container(0, 0, 40, 30, top_hat_image)
    Red_Cap = container(0, 0, 40, 30, red_cap_image)
    Party_Hat = container(0, 0, 40, 30, party_hat_image)
    Witch_Hat = container(0, 0, 40, 30, witch_hat_image)
    Mexican_Hat = container(0, 0, 40, 30, mexican_hat_image)
    King_Hat = container(0, 0, 40, 30, king_hat_image)

    #achievements
    First_Steps = container(1280, 500, 250, 100, first_steps_image)
    Climb_The_Top = container(1280, 500, 250, 100, climb_the_top_image)
    Cactus_Climber = container(1280, 500, 250, 100, cactus_climber_image)
    Climb = container(1280, 500, 250, 100, climb_image)
    Dont_Catch_On_Fire = container(1280, 500, 250, 100, dont_catch_on_fire_image)
    Dont_Get_Hit = container(1280, 500, 250, 100, dont_get_hit_image)
    Expert = container(1280, 500, 250, 100, expert_image)
    The_True_Cactus_Climber = container(1280, 500, 250, 100, the_true_cactus_climber_image)

    show_First_Steps = False
    show_Climb_The_Top = False
    show_Cactus_Climber = False
    show_Climb = False
    show_Dont_Catch_On_Fire = False
    show_Dont_Get_Hit = False
    show_Expert = False
    show_The_True_Cactus_Climber = False

    #find the only two powerups equipped
    powerups = ['Skip_equipped', 'Time_Stop_equipped', 'Invincibility_equipped', 'Shrink_Bird_equipped', 'Shrink_Cactus_equipped']
    powerups_images = {'Time_Stop_equipped': time_stop_image, 'Skip_equipped': skip_image, 'Invincibility_equipped': invincibility_image, 'Shrink_Bird_equipped': shrink_bird_image, 'Shrink_Cactus_equipped': shrink_cactus_image}
    powerups_count = 0
    first_powerup = None
    second_powerup = None
    for equip in powerups:
        if data_shop[equip]:
            powerups_count += 1
            if powerups_count == 1:
                first_powerup_image = powerups_images[equip]
                first_powerup = equip
            elif powerups_count >= 2:
                second_powerup_image = powerups_images[equip]
                second_powerup = equip
                break

    skip_start_time = -10
    freeze = False
    freeze_start_time = -20
    shield = False
    shield_start_time = -20
    shrink_bird = False
    shrink_bird_start_time = -15
    shrink_cactus = False

    shield_rect = Rect(player_obj.x - 25, player_obj.y - 50, 100, 50)
    last_key_pressed = "up"

    bird_view = container(0, 300, 740, 100, bottom_cactus_image)
    Money = container(1030, 600, 250, 100, money_image)

    win = False
    reached_top = False
    run = True
    FPS = 60
    
    #where the pyramid and cactus is
    bg_y = 0
    cactus_y = -500

    clock = time.Clock()
    while run:
        clock.tick(FPS)

        now = time.get_ticks() / 1000 #get time in seconds 
        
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

            elif e.type == MOUSEBUTTONDOWN and not win:

                mousex, mousey = scale_mouse_pos(*e.pos)

                if first_powerup is not None:
                    first_powerup_rect = Rect(1030, 270, 250, 100)

                    if first_powerup_rect.collidepoint(mousex, mousey):
                        if first_powerup == 'Skip_equipped' and (now - skip_start_time) >= 10: #10 second cooldown

                            if difficulty == "easy":
                                limit = 47
                            elif difficulty == "normal":
                                limit = 107
                            elif difficulty == "hard":
                                limit = 207

                            if meters_up <= limit:

                                skip_start_time = time.get_ticks() / 1000

                                cactus_y += 500
                                bg_y += 500
                                bird.y += 1500
                                fireball.y += 1500

                                data_shop['money'] += 10

                                if difficulty == "easy":
                                    data_easy['meters_up'] += 10
                                elif difficulty == "normal":
                                    data_normal['meters_up'] += 10
                                elif difficulty == "hard":
                                    data_hard['meters_up'] += 10
                                meters_up += 10

                        elif first_powerup == 'Time_Stop_equipped' and (now - freeze_start_time) >= 20: #20 second cooldown
                            freeze_start_time = time.get_ticks() / 1000
                            if data_options['play_music'] == True:
                                maintheme_channel.pause()
                                freeze_channel.play(freeze_music)
                            freeze = True

                        elif first_powerup == 'Invincibility_equipped' and (now - shield_start_time) >= 20: #20 second cooldown
                            shield_start_time = time.get_ticks() / 1000
                            shield = True

                        elif first_powerup == 'Shrink_Bird_equipped' and (now - shrink_bird_start_time) >= 15: #15 second cooldown
                            shrink_bird_start_time = time.get_ticks() / 1000
                            shrink_bird = True

                        elif first_powerup == 'Shrink_Cactus_equipped':
                            shrink_cactus = True

                if second_powerup is not None:
                    second_powerup_rect = Rect(1030, 400, 250, 100)

                    if second_powerup_rect.collidepoint(mousex, mousey):

                        if second_powerup == 'Time_Stop_equipped' and (now - freeze_start_time) >= 20: #20 second cooldown
                            freeze_start_time = time.get_ticks() / 1000
                            if data_options['play_music'] == True:
                                maintheme_channel.pause()
                                freeze_channel.play(freeze_music)
                            freeze = True
                            
                        elif second_powerup == 'Invincibility_equipped' and (now - shield_start_time) >= 20: #20 second cooldown
                            shield_start_time = time.get_ticks() / 1000
                            shield = True

                        elif second_powerup == 'Shrink_Bird_equipped' and (now - shrink_bird_start_time) >= 15: #15 second cooldown
                            shrink_bird_start_time = time.get_ticks() / 1000
                            shrink_bird = True

                        elif second_powerup == 'Shrink_Cactus_equipped':
                            shrink_cactus = True

        #set to false after time is up
        if freeze_start_time != -20 and (now - freeze_start_time) >= 10:
            if data_options['play_music'] == True:
                maintheme_channel.unpause()
            freeze = False
        if shield_start_time != -20 and (now - shield_start_time) >= 10:
            shield = False
        if shrink_bird_start_time != -15 and (now - shrink_bird_start_time) >= 10:
            shrink_bird = False

        #create the collision thingies
        fireball_rect = Rect(fireball.x, fireball.y, fireball.width, fireball.height)
        if shrink_bird:
            bird_rect = Rect(bird.x, bird.y, 50, 50)
        else:
            bird_rect = Rect(bird.x, bird.y, bird.width, bird.height)
        bird_view_rect = Rect(bird_view.x, bird_view.y, bird_view.width, bird_view.height)
        player_rect = Rect(player_obj.x, player_obj.y, player_obj.width, player_obj.height)

        #Fireball collision logic
        if player_rect.colliderect(fireball_rect):
            maintheme.stop()
            freeze_music.stop()
            save_data()
            if data_options['play_sfx'] == True:
                fire_sound.play()
            vid_preview("fireball")
            from menu_scripts.menus import mainmenu
            return mainmenu()

        #Bird collision logic
        elif player_rect.colliderect(bird_rect):
            maintheme.stop()
            freeze_music.stop()
            save_data()
            if data_options['play_sfx'] == True:
                bird_sound.play()
            vid_preview("bird")
            from menu_scripts.menus import mainmenu
            return mainmenu()
        
        keys = key.get_pressed()
        if not win:
            if not(keys[K_a] and keys[K_d]) and not(keys[K_LEFT] and keys[K_RIGHT]) and not(keys[K_a] and keys[K_RIGHT]) and not(keys[K_LEFT] and keys[K_d]):
                #move up-left
                if keys[K_a] or keys[K_LEFT]:
                    if not move:

                        data_shop['money'] += 1
                        if difficulty == "easy":
                            data_easy['meters_up'] += 1
                        elif difficulty == "normal":
                            data_normal['meters_up'] += 1
                        elif difficulty == "hard":
                            data_hard['meters_up'] += 1

                        meters_up += 1
                        player_obj.image = flipped_player_image
                        player_obj.x -= 150

                        if last_key_pressed == "up":
                            Shield.x = player_obj.x - 25
                            Shield.y = player_obj.y - 50
                            shield_rect = Rect(player_obj.x - 25, player_obj.y - 50, 100, 50)
                        elif last_key_pressed == "down":
                            Shield.x = player_obj.x - 50
                            Shield.y = player_obj.y
                            shield_rect = Rect(player_obj.x - 50, player_obj.y, 50, 100)

                        cactus_y += 50
                        bg_y += 50
                        bird.y += 150
                        fireball.y += 150
                        move = True

                #move up-right
                elif keys[K_d] or keys[K_RIGHT]:
                    if move:

                        data_shop['money'] += 1
                        if difficulty == "easy":
                            data_easy['meters_up'] += 1
                        elif difficulty == "normal":
                            data_normal['meters_up'] += 1
                        elif difficulty == "hard":
                            data_hard['meters_up'] += 1

                        meters_up += 1
                        player_obj.image = player_image
                        player_obj.x += 150

                        if data_achievements['first_steps'] == False:
                            data_achievements['first_steps'] = True
                            if data_options['play_sfx'] == True:
                                achievement_channel.play(achievement_sound)
                            show_First_Steps = True

                        if last_key_pressed == "up":
                            Shield.x = player_obj.x - 25
                            Shield.y = player_obj.y - 50
                            shield_rect = Rect(player_obj.x - 25, player_obj.y - 50, 100, 50)
                        elif last_key_pressed == "down":
                            Shield.x = player_obj.x - 50
                            Shield.y = player_obj.y
                            shield_rect = Rect(player_obj.x - 50, player_obj.y, 50, 100)

                        cactus_y += 50
                        bg_y += 50
                        bird.y += 150
                        fireball.y += 150
                        move = False

                elif (keys[K_s] or keys[K_DOWN]) and shield:
                    Shield.image = rotated_shield_image
                    Shield.x = player_obj.x - 50
                    Shield.y = player_obj.y
                    last_key_pressed = "down"
                    shield_rect = Rect(player_obj.x - 50, player_obj.y, 50, 100)

                elif (keys[K_w] or keys[K_UP]) and shield:
                    Shield.image = shield_image
                    Shield.x = player_obj.x - 25
                    Shield.y = player_obj.y - 50
                    last_key_pressed = "up"
                    shield_rect = Rect(player_obj.x - 25, player_obj.y - 50, 100, 50)
        
        #shield collision logic
        if shield_rect.colliderect(fireball_rect) and shield:
            fireball.y = -1000
            fireball.x = choice([585, 760])
            if difficulty == "easy":
                data_easy['fireballs_dodged'] += 1
            elif difficulty == "normal":
                data_normal['fireballs_dodged'] += 1
            elif difficulty == "hard":
                data_hard['fireballs_dodged'] += 1
            fireballs_dodged += 1

        elif shield_rect.colliderect(bird_rect) and shield:
            bird.x = -1000
            bird.y = randint(300, 800)
            if difficulty == "easy":
                data_easy['birds_dodged'] += 1
            elif difficulty == "normal":
                data_normal['birds_dodged'] += 1
            elif difficulty == "hard":
                data_hard['birds_dodged'] += 1
            birds_dodged += 1

        #speed of the fireball
        if not win and not freeze:
            if difficulty != "hard":
                fireball.y += 10
            elif difficulty == "hard":
                fireball.y += 25

        #reset fireball to up off screen
        if fireball.y >= game_surface.get_height():
            fireball.y = -1000
            fireball.x = choice([585, 760])
            if difficulty == "easy":
                data_easy['fireballs_dodged'] += 1
            elif difficulty == "normal":
                data_normal['fireballs_dodged'] += 1
            elif difficulty == "hard":
                data_hard['fireballs_dodged'] += 1
            fireballs_dodged += 1

        #speed of the bird
        if not win and not freeze:
            if difficulty != "hard":
                bird.x += 10
            elif difficulty == "hard":
                bird.x += 25

        #reset the bird left off screen
        if bird.x >= game_surface.get_width() or bird.y >= game_surface.get_height():
            bird.x = -1000
            bird.y = randint(300, 800)
            if difficulty == "easy":
                data_easy['birds_dodged'] += 1
            elif difficulty == "normal":
                data_normal['birds_dodged'] += 1
            elif difficulty == "hard":
                data_hard['birds_dodged'] += 1
            birds_dodged += 1

        #check if player reached the top
        if difficulty == "easy":
            if shrink_cactus and meters_up >= 29:
                reached_top = True
            elif not shrink_cactus and meters_up >= 57:
                reached_top = True

        elif difficulty == "normal":
            if shrink_cactus and meters_up >= 59:
                reached_top = True
            elif not shrink_cactus and meters_up >= 117:
                reached_top = True

        elif difficulty == "hard":
            if shrink_cactus and meters_up >= 109:
                reached_top = True
            elif not shrink_cactus and meters_up >= 217:
                reached_top = True

        #win condition when player reaches top
        if reached_top:

            #gain achievement
            if data_achievements['climb_the_top'] == False:
                data_achievements['climb_the_top'] = True
                if data_options['play_sfx'] == True:
                    achievement_channel.play(achievement_sound)
                show_Climb_The_Top = True

            #gain money bonus
            if not win:
                if difficulty == "easy":
                    data_shop['money'] += 50
                elif difficulty == "normal":
                    data_shop['money'] += 100
                elif difficulty == "hard":
                    data_shop['money'] += 200
                    if data_achievements['expert'] == False:
                        data_achievements['expert'] = True
                        if data_options['play_sfx'] == True:
                            achievement_channel.play(achievement_sound)
                        show_Expert = True
            win = True
        
        #render text
        fireballs_dodged_text = medium_font.render(f"Fireballs Dodged: {fireballs_dodged}", 1, WHITE)
        birds_dodged_text = medium_font.render(f"Birds Dodged: {birds_dodged}", 1, WHITE)
        money_text = large_font.render(f"{data_shop['money']} : ", 1, LIGHT_GREEN)

        #gain achievements
        if data_easy['meters_up'] + data_normal['meters_up'] + data_hard['meters_up'] >= 500 and not data_achievements['climb']:
            data_achievements['climb'] = True
            if data_options['play_sfx'] == True:
                achievement_channel.play(achievement_sound)
            show_Climb = True
        if data_easy['meters_up'] + data_normal['meters_up'] + data_hard['meters_up'] >= 1000 and not data_achievements['cactus_climber']:
            data_achievements['cactus_climber'] = True
            if data_options['play_sfx'] == True:
                achievement_channel.play(achievement_sound)
            show_Cactus_Climber = True
        if data_easy['meters_up'] + data_normal['meters_up'] + data_hard['meters_up'] >= 10000 and not data_achievements['the_true_cactus_climber']:
            data_achievements['the_true_cactus_climber'] = True
            if data_options['play_sfx'] == True:
                achievement_channel.play(achievement_sound)
            show_The_True_Cactus_Climber = True

        if data_easy['fireballs_dodged'] + data_normal['fireballs_dodged'] + data_hard['fireballs_dodged'] >= 500 and not data_achievements['dont_catch_on_fire']:
            data_achievements['dont_catch_on_fire'] = True
            if data_options['play_sfx'] == True:
                achievement_channel.play(achievement_sound)
            show_Dont_Catch_On_Fire = True
        if data_easy['birds_dodged'] + data_normal['birds_dodged'] + data_hard['birds_dodged'] >= 500 and not data_achievements['dont_get_hit']:
            data_achievements['dont_get_hit'] = True
            if data_options['play_sfx'] == True:
                achievement_channel.play(achievement_sound)
            show_Dont_Get_Hit = True

        #Set the background colour
        game_surface.fill((204, 102, 0))

        #sets how tall the cactus is based on difficulty
        if difficulty == "easy":
            if shrink_cactus:
                game_surface.blit(top_cactus_image, (640, cactus_y - 600)) #29 meters tall now
                game_surface.blit(bottom_cactus_image, (640, cactus_y))
            else:
                game_surface.blit(top_cactus_image, (640, cactus_y - 2000))
                game_surface.blit(mid_cactus_image, (640, cactus_y - 1000))
                game_surface.blit(bottom_cactus_image, (640, cactus_y))
        elif difficulty == "normal":
            if shrink_cactus:
                game_surface.blit(top_cactus_image, (640, cactus_y - 2100)) #59 meters tall now
                game_surface.blit(mid_cactus_image, (640, cactus_y - 1100))
                game_surface.blit(mid_cactus_image, (640, cactus_y - 1000))
                game_surface.blit(bottom_cactus_image, (640, cactus_y))
            else:
                game_surface.blit(top_cactus_image, (640, cactus_y - 5000))
                game_surface.blit(mid_cactus_image, (640, cactus_y - 4000))
                game_surface.blit(mid_cactus_image, (640, cactus_y - 3000))
                game_surface.blit(mid_cactus_image, (640, cactus_y - 2000))
                game_surface.blit(mid_cactus_image, (640, cactus_y - 1000))
                game_surface.blit(bottom_cactus_image, (640, cactus_y))
        elif difficulty == "hard":
            if shrink_cactus:
                game_surface.blit(top_cactus_image, (640, cactus_y - 4600)) #109 meters tall now
                game_surface.blit(mid_cactus_image, (640, cactus_y - 3600))
                game_surface.blit(mid_cactus_image, (640, cactus_y - 3000))
                game_surface.blit(mid_cactus_image, (640, cactus_y - 2000))
                game_surface.blit(mid_cactus_image, (640, cactus_y - 1000))
                game_surface.blit(bottom_cactus_image, (640, cactus_y))
            else:
                game_surface.blit(top_cactus_image, (640, cactus_y - 10000))
                game_surface.blit(mid_cactus_image, (640, cactus_y - 9000))
                game_surface.blit(mid_cactus_image, (640, cactus_y - 8000))
                game_surface.blit(mid_cactus_image, (640, cactus_y - 7000))
                game_surface.blit(mid_cactus_image, (640, cactus_y - 6000))
                game_surface.blit(mid_cactus_image, (640, cactus_y - 5000))
                game_surface.blit(mid_cactus_image, (640, cactus_y - 4000))
                game_surface.blit(mid_cactus_image, (640, cactus_y - 3000))
                game_surface.blit(mid_cactus_image, (640, cactus_y - 2000))
                game_surface.blit(mid_cactus_image, (640, cactus_y - 1000))
                game_surface.blit(bottom_cactus_image, (640, cactus_y))

        #render pyramid
        game_surface.blit(bg_image, (0, bg_y))

        #show red dogde text when fireball above player
        if fireball.y >= 0 and player_obj.y >= fireball.y:
            if fireball.x == 585 and player_obj.x == 590:
                game_surface.blit(dodge_text_red, (player_obj.x - 10, player_obj.y - 30))
                if data_options['play_sfx'] == True:
                    dodge_music.play()
            elif fireball.x == 760 and player_obj.x == 740:
                game_surface.blit(dodge_text_red, (player_obj.x + 10, player_obj.y - 30))
                if data_options['play_sfx'] == True:
                    dodge_music.play()
        
        #show white dodge text when player is in bird's view
        if bird_rect.colliderect(bird_view_rect): 
            if player_obj.x == 590:  
                game_surface.blit(dodge_text, (player_obj.x - 10, player_obj.y - 30))
            elif player_obj.x == 740:  
                game_surface.blit(dodge_text, (player_obj.x + 10, player_obj.y - 30))
            if data_options['play_sfx'] == True:
                dodge_music.play()
        
        #render the Score on screen
        game_surface.blit(score_text, (1100, 50))
        game_surface.blit(fireballs_dodged_text, (game_surface.get_width() - fireballs_dodged_text.get_width() - 10, 200))
        game_surface.blit(birds_dodged_text, (game_surface.get_width() - birds_dodged_text.get_width() - 10, 150))
        if difficulty == "easy":
            if shrink_cactus:
                meter_limit = 29
            else:
                meter_limit = 57
            meters_text = medium_font.render(f"Meters Up: {meters_up}/{meter_limit}", 1, WHITE)
            game_surface.blit(meters_text, (game_surface.get_width() - meters_text.get_width() - 10, 100))
        elif difficulty == "normal":
            if shrink_cactus:
                meter_limit = 59
            else:
                meter_limit = 117
            meters_text = medium_font.render(f"Meters Up: {meters_up}/{meter_limit}", 1, WHITE)
            game_surface.blit(meters_text, (game_surface.get_width() - meters_text.get_width() - 10, 100))
        elif difficulty == "hard":
            if shrink_cactus:
                meter_limit = 109
            else:
                meter_limit = 217
            meters_text = medium_font.render(f"Meters Up: {meters_up}/{meter_limit}", 1, WHITE)
            game_surface.blit(meters_text, (game_surface.get_width() - meters_text.get_width() - 10, 100))

        #show the 2 powerups
        if powerups_count == 1:
            game_surface.blit(first_powerup_image, (1030, 270))
        elif powerups_count == 2:
            game_surface.blit(first_powerup_image, (1030, 270))
            game_surface.blit(second_powerup_image, (1030, 400))

        if first_powerup is not None:
            match first_powerup:
                case 'Skip_equipped':
                    if skip_start_time != -10:
                        progress_percent = (now - skip_start_time) / 10
                    else:
                        progress_percent = 1
                case 'Time_Stop_equipped':
                    if freeze_start_time != -20:
                        progress_percent = (now - freeze_start_time) / 20
                    else:
                        progress_percent = 1
                case 'Invincibility_equipped':#
                    if shield_start_time != -20:
                        progress_percent = (now - shield_start_time) / 20
                    else:
                        progress_percent = 1
                case 'Shrink_Bird_equipped':
                    if shrink_bird_start_time != -15:
                        progress_percent = (now - shrink_bird_start_time) / 15
                    else:
                        progress_percent = 1
                case 'Shrink_Cactus_equipped':
                    progress_percent = 1
            if progress_percent > 1:
                progress_percent = 1

            if progress_percent < 1:
                first_powerup_bar_colour = RED
            else:
                first_powerup_bar_colour = GREEN

            #draw the cooldown bar
            first_powerup_fill_width = int((progress_percent) * BAR_WIDTH)
            draw.rect(game_surface, first_powerup_bar_colour, (1040, 250, first_powerup_fill_width, BAR_HEIGHT))
            draw.rect(game_surface, (100, 100, 100), (1040, 250, BAR_WIDTH, BAR_HEIGHT), 2) #the bar outline

        if second_powerup is not None:
            match second_powerup:
                case 'Time_Stop_equipped':
                    if freeze_start_time != -20:
                        progress_percent = (now - freeze_start_time) / 20
                    else:
                        progress_percent = 1
                case 'Invincibility_equipped':#
                    if shield_start_time != -20:
                        progress_percent = (now - shield_start_time) / 20
                    else:
                        progress_percent = 1
                case 'Shrink_Bird_equipped':
                    if shrink_bird_start_time != -15:
                        progress_percent = (now - shrink_bird_start_time) / 15
                    else:
                        progress_percent = 1
                case 'Shrink_Cactus_equipped':
                    progress_percent = 1
            if progress_percent > 1:
                progress_percent = 1

            if progress_percent < 1:
                second_powerup_bar_colour = RED
            else:
                second_powerup_bar_colour = GREEN

            second_powerup_fill_width = int((progress_percent) * BAR_WIDTH)
            draw.rect(game_surface, second_powerup_bar_colour, (1040, 380, second_powerup_fill_width, BAR_HEIGHT))
            draw.rect(game_surface, (100, 100, 100), (1040, 380, BAR_WIDTH, BAR_HEIGHT), 2) #the bar outline

        #render player and money amount
        game_surface.blit(money_text, ((game_surface.get_width() - money_text.get_width() - 225), 600))
        game_surface.blit(player_obj.image, (player_obj.x, player_obj.y))

        #sets the position of the hat so it is on the player at all times
        if data_shop['cowboy_hat_equipped'] == True:
            if player_obj.x == 740:
                Cowboy_Hat.x = 755
            elif player_obj.x == 590:
                Cowboy_Hat.x = 585
            game_surface.blit(Cowboy_Hat.image, (Cowboy_Hat.x, player_obj.y - 20))
        if data_shop['detective_hat_equipped'] == True:
            if player_obj.x == 740:
                Detective_Hat.x = 755
            elif player_obj.x == 590:
                Detective_Hat.x = 585
            game_surface.blit(Detective_Hat.image, (Detective_Hat.x, player_obj.y - 20))
        if data_shop['top_hat_equipped'] == True:
            if player_obj.x == 740:
                Top_Hat.x = 755
            elif player_obj.x == 590:
                Top_Hat.x = 585
            game_surface.blit(Top_Hat.image, (Top_Hat.x, player_obj.y - 20))
        if data_shop['red_cap_equipped'] == True:
            if player_obj.x == 740:
                Red_Cap.image = small_red_cap_image
                Red_Cap.x = 750
            elif player_obj.x == 590:
                Red_Cap.image = small_flipped_red_cap_image
                Red_Cap.x = 590
            game_surface.blit(Red_Cap.image, (Red_Cap.x, player_obj.y - 20))
        if data_shop['party_hat_equipped'] == True:
            if player_obj.x == 740:
                Party_Hat.x = 755
            elif player_obj.x == 590:
                Party_Hat.x = 585
            game_surface.blit(Party_Hat.image, (Party_Hat.x, player_obj.y - 20))
        if data_shop['witch_hat_equipped'] == True:
            if player_obj.x == 740:
                Witch_Hat.x = 755
            elif player_obj.x == 590:
                Witch_Hat.x = 585
            game_surface.blit(Witch_Hat.image, (Witch_Hat.x, player_obj.y - 20))
        if data_shop['mexican_hat_equipped'] == True:
            if player_obj.x == 740:
                Mexican_Hat.x = 755
            elif player_obj.x == 590:
                Mexican_Hat.x = 585
            game_surface.blit(Mexican_Hat.image, (Mexican_Hat.x, player_obj.y - 20))
        if data_shop['king_hat_equipped'] == True:
            if player_obj.x == 740:
                King_Hat.x = 755
            elif player_obj.x == 590:
                King_Hat.x = 585
            game_surface.blit(King_Hat.image, (King_Hat.x, player_obj.y - 20))

        if shield:
            game_surface.blit(Shield.image, (Shield.x, Shield.y))

        #render obstacles
        if not win:
            if shrink_bird:
                game_surface.blit(small_bird_image, (bird.x, bird.y))
            else:
                game_surface.blit(bird.image, (bird.x, bird.y))
            game_surface.blit(fireball.image, (fireball.x, fireball.y))
        game_surface.blit(Money.image, (Money.x, Money.y))

        #play Achievement Animation
        if show_First_Steps:
            if First_Steps.x > 1030:
                First_Steps.x -= 5
                game_surface.blit(First_Steps.image, (First_Steps.x, First_Steps.y))
            else:
                game_surface.blit(First_Steps.image, (1030, First_Steps.y))
                First_Steps.x -= 5
                if First_Steps.x < 500:
                    show_First_Steps = False
        if show_Climb_The_Top:
            if Climb_The_Top.x > 1030:
                Climb_The_Top.x -= 5
                game_surface.blit(Climb_The_Top.image, (Climb_The_Top.x, Climb_The_Top.y))
            else:
                game_surface.blit(Climb_The_Top.image, (1030, Climb_The_Top.y))
                Climb_The_Top.x -= 5
                if Climb_The_Top.x < 500:
                    show_Climb_The_Top = False
        if show_Cactus_Climber:
            if Cactus_Climber.x > 1030:
                Cactus_Climber.x -= 5
                game_surface.blit(Cactus_Climber.image, (Cactus_Climber.x, Cactus_Climber.y))
            else:
                game_surface.blit(Cactus_Climber.image, (1030, Cactus_Climber.y))
                Cactus_Climber.x -= 5
                if Cactus_Climber.x < 500:
                    show_Cactus_Climber = False
        if show_Climb:
            if Climb.x > 1030:
                Climb.x -= 5
                game_surface.blit(Climb.image, (Climb.x, Climb.y))
            else:
                game_surface.blit(Climb.image, (1030, Climb.y))
                Climb.x -= 5
                if Climb.x < 500:
                    show_Climb = False
        if show_Dont_Catch_On_Fire:
            if Dont_Catch_On_Fire.x > 1030:
                Dont_Catch_On_Fire.x -= 5
                game_surface.blit(Dont_Catch_On_Fire.image, (Dont_Catch_On_Fire.x, Dont_Catch_On_Fire.y))
            else:
                game_surface.blit(Dont_Catch_On_Fire.image, (1030, Dont_Catch_On_Fire.y))
                Dont_Catch_On_Fire.x -= 5
                if Dont_Catch_On_Fire.x < 500:
                    show_Dont_Catch_On_Fire = False
        if show_Dont_Get_Hit:
            if Dont_Get_Hit.x > 1030:
                Dont_Get_Hit.x -= 5
                game_surface.blit(Dont_Get_Hit.image, (Dont_Get_Hit.x, Dont_Get_Hit.y))
            else:
                game_surface.blit(Dont_Get_Hit.image, (1030, Dont_Get_Hit.y))
                Dont_Get_Hit.x -= 5
                if Dont_Get_Hit.x < 500:
                    show_Dont_Get_Hit = False
        if show_Expert:
            if Expert.x > 1030:
                Expert.x -= 5
                game_surface.blit(Expert.image, (Expert.x, Expert.y))
            else:
                game_surface.blit(Expert.image, (1030, Expert.y))
                Expert.x -= 5
                if Expert.x < 500:
                    show_Expert = False
        if show_The_True_Cactus_Climber:
            if The_True_Cactus_Climber.x > 1030:
                The_True_Cactus_Climber.x -= 5
                game_surface.blit(The_True_Cactus_Climber.image, (The_True_Cactus_Climber.x, The_True_Cactus_Climber.y))
            else:
                game_surface.blit(The_True_Cactus_Climber.image, (1030, The_True_Cactus_Climber.y))
                The_True_Cactus_Climber.x -= 5
                if The_True_Cactus_Climber.x < 500:
                    show_The_True_Cactus_Climber = False
                
        if win:
            #render win text
            game_surface.blit(win_text, (575, 0))
            game_surface.blit(win1_text, (550, 50))
            game_surface.blit(down_text, (460, 575))

            #go back
            keys = key.get_pressed()
            if keys[K_a] or keys[K_LEFT]:
                freeze_music.stop()
                save_data()
                vid_preview("end")
                from menu_scripts.menus import mainmenu
                return mainmenu()
            
        render_to_screen()