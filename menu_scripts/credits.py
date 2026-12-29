from Container import container
from pygame import event, QUIT, VIDEORESIZE, KEYDOWN, K_F11, K_ESCAPE, MOUSEBUTTONDOWN, Rect, time

from assets import back_image, credits_bg_image

from window_scripts.resize import handle_resize, toggle_fullscreen, is_fullscreen, game_surface, render_to_screen, scale_mouse_pos
from sys import exit

def credits():
    
    Back = container(1030, 600, 250, 100, back_image)
    Credits = container(0, 0, game_surface.get_width(), game_surface.get_height(), credits_bg_image)
    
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

            #go back
            elif e.type == MOUSEBUTTONDOWN:
                mousex, mousey = scale_mouse_pos(*e.pos)
                back_rect = Rect(Back.x, Back.y, Back.width, Back.height)
                if back_rect.collidepoint(mousex, mousey):
                    from menu_scripts.menus import start
                    return start()
                
        #render image
        game_surface.blit(Credits.image, (Credits.x, Credits.y))
        game_surface.blit(Back.image, (Back.x, Back.y))
        render_to_screen()