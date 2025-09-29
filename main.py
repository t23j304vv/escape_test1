import pygame
import sys

def main():
    pygame.init()
    screen = pygame.display.set_mode((687,312))
    clock = pygame.time.Clock()
    
    img_bg = pygame.image.load("item3.png")
    img_it = pygame.image.load("item1.png")
    img_it_on = pygame.image.load("item2.png")

    pic_st = 2
    
    while True:

        """ イベント """
        for event in pygame.event.get():
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                if pic_st == 1:
                    pic_st = 2

            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
        
        """ マウスカーソル位置捕捉 """
        x, y = pygame.mouse.get_pos()
        if pic_st != 2:
            if 509 <= x <= 545 and 239 <= y <= 291:
                pic_st = 1
            else:
                pic_st = 0
        
        """ 背景・ブロック描画 """
        screen.blit(img_bg, [0, 0])
        if pic_st == 0:
            screen.blit(img_it, [509, 239])
        elif pic_st == 1:
            screen.blit(img_it_on, [509, 239])
        pygame.display.update()
        
        clock.tick(30)
        
        
if __name__ == '__main__':
    main()
