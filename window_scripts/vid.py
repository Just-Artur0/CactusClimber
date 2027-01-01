from pygame import event, QUIT, VIDEORESIZE, KEYDOWN, K_F11, K_ESCAPE, time
from window_scripts.resize import handle_resize, toggle_fullscreen, is_fullscreen, render_to_screen, game_surface

from assets import begin_1_image, begin_2_image, begin_3_image, begin_4_image, begin_5_image, begin_6_image, begin_7_image, begin_8_image, begin_9_image, begin_10_image
from assets import end_1_image, end_2_image, end_3_image, end_4_image, end_5_image, end_6_image, end_7_image, end_8_image, end_9_image, end_10_image, end_11_image, end_12_image
from assets import end_13_image, end_14_image, end_15_image, end_16_image, end_17_image, end_18_image, end_19_image, birddeath_1_image, birddeath_2_image, birddeath_3_image
from assets import birddeath_4_image, birddeath_5_image, birddeath_6_image, birddeath_7_image, birddeath_8_image, birddeath_9_image, birddeath_10_image, birddeath_11_image
from assets import fireballdeath_1_image, fireballdeath_2_image, fireballdeath_3_image, fireballdeath_4_image, fireballdeath_5_image, fireballdeath_6_image, fireballdeath_7_image
from assets import fireballdeath_8_image, fireballdeath_9_image, fireballdeath_10_image, fireballdeath_11_image, fireballdeath_12_image, catch_on_fire_image, get_hit_image, achievement_sound, maintheme

from data.data import save_data, data_achievements, data_options
from sys import exit
from Container import container

def vid_preview(video="begin"):

    #achievements
    Catch_On_Fire = container(1280, 500, 250, 100, catch_on_fire_image)
    Get_Hit = container(1280, 500, 250, 100, get_hit_image)

    show_Catch_On_Fire = False
    show_Get_Hit = False

    clock = time.Clock()

    match video:
        case "begin":
            clip = [(200, begin_1_image),
                    (200, begin_2_image),
                    (200, begin_3_image),
                    (200, begin_4_image),
                    (200, begin_5_image),
                    (200, begin_6_image),
                    (200, begin_7_image),
                    (200, begin_8_image),
                    (200, begin_9_image),
                    (200, begin_10_image)]
        
        case "end":
            clip = [(250, end_1_image),
                    (250, end_2_image),
                    (250, end_3_image),
                    (250, end_4_image),
                    (250, end_5_image),
                    (250, end_6_image),
                    (250, end_7_image),
                    (250, end_8_image),
                    (250, end_9_image),
                    (250, end_10_image),
                    (250, end_11_image),
                    (250, end_12_image),
                    (250, end_13_image),
                    (250, end_14_image),
                    (250, end_15_image),
                    (250, end_16_image),
                    (250, end_17_image),
                    (250, end_18_image),
                    (250, end_19_image)]
        
        case "bird":
            if data_achievements['get_hit'] == False:
                data_achievements['get_hit'] = True
                if data_options['play_sfx'] == True:
                    achievement_sound.play()
                show_Get_Hit = True

            clip = [(330, birddeath_1_image),
                    (330, birddeath_2_image),
                    (330, birddeath_3_image),
                    (330, birddeath_4_image),
                    (330, birddeath_5_image),
                    (330, birddeath_6_image),
                    (330, birddeath_7_image),
                    (330, birddeath_8_image),
                    (330, birddeath_9_image),
                    (330, birddeath_10_image),
                    (330, birddeath_11_image)]
        
        case "fireball":
            if data_achievements['catch_on_fire'] == False:
                data_achievements['catch_on_fire'] = True
                if data_options['play_sfx'] == True:
                    achievement_sound.play()
                show_Catch_On_Fire = True

            clip = [(250, fireballdeath_1_image),
                    (250, fireballdeath_2_image),
                    (250, fireballdeath_3_image),
                    (250, fireballdeath_4_image),
                    (250, fireballdeath_5_image),
                    (250, fireballdeath_6_image),
                    (250, fireballdeath_7_image),
                    (250, fireballdeath_8_image),
                    (250, fireballdeath_9_image),
                    (250, fireballdeath_10_image),
                    (250, fireballdeath_11_image),
                    (250, fireballdeath_12_image)]
        
    #duration is in milliseconds
    for duration, frame_image in clip:

        start_time = time.get_ticks()

        running = True
        while running:
            clock.tick(60)

            now = time.get_ticks()

            events = event.get()
            for e in events:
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

            #render the frame
            game_surface.blit(frame_image, (0, 0))

            #play achievement animation
            if show_Catch_On_Fire:
                if Catch_On_Fire.x > 1030:
                    Catch_On_Fire.x -= 5
                    game_surface.blit(Catch_On_Fire.image, (Catch_On_Fire.x, Catch_On_Fire.y))
                else:
                    game_surface.blit(Catch_On_Fire.image, (1030, Catch_On_Fire.y))
                    Catch_On_Fire.x -= 5
                    if Catch_On_Fire.x < 500:
                        show_Catch_On_Fire = False
            if show_Get_Hit:
                if Get_Hit.x > 1030:
                    Get_Hit.x -= 5
                    game_surface.blit(Get_Hit.image, (Get_Hit.x, Get_Hit.y))
                else:
                    game_surface.blit(Get_Hit.image, (1030, Get_Hit.y))
                    Get_Hit.x -= 5
                    if Get_Hit.x < 500:
                        show_Get_Hit = False
    
            render_to_screen()

            #Wait for the duration and go to the next frame
            if now - start_time >= duration:
                running = False

    maintheme.stop()
    save_data()