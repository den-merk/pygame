import pygame
from random import randint as ran

pygame.init()

screen = pygame.display.set_mode((1060, 600))
clock = pygame.time.Clock()
FPS = 30
running = True

cat = pygame.image.load("cat.png").convert_alpha()
cat2 = pygame.image.load("cat2.png").convert_alpha()
cat3 = pygame.image.load("cat3.png").convert_alpha()

bg = pygame.image.load("bg.png").convert_alpha()
truba = pygame.image.load("truba.png").convert_alpha()
truba2 = pygame.transform.flip(truba, 1, 0)

x = 200
y = 300
v_y = 0

ts_im = pygame.image.load("truba.png").convert_alpha()
ts_im2 =pygame.image.load("truba2.png").convert_alpha()

t1_p = [1000,ran(100, 500)]
t2_p = [1375,ran(100, 500)]
t3_p = [1750,ran(100, 500)]

is_game_over = False
game_over_img = pygame.image.load("game_over.png").convert_alpha()

f1 = pygame.font.SysFont('arial', 36)
wow = 1
text = f1.render(str(wow), True, (0, 0, 0))

while running: 
    clock.tick(FPS)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        
        if event.type == pygame.KEYDOWN:
            keys = pygame.key.get_pressed()
            if keys[pygame.K_SPACE]:
                v_y = 15
            if keys[pygame.K_r] and is_game_over:
                is_game_over = False
                t1_p = [1000,ran(100, 500)]
                t2_p = [1375,ran(100, 500)]
                t3_p = [1750,ran(100, 500)]
                x = 200
                y = 300
                v_y = 0
                wow = 1
                text = f1.render(str(wow), True, (0, 0, 0))
            if keys[pygame.K_q] and is_game_over:
                running = False
        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:
                v_y = 15

    screen.blit(bg, (0, 0))

    if v_y > 7:
        screen.blit(cat3, (x, y-50))
    elif 7 >= v_y >= -2:
        screen.blit(cat, (x, y-50))
    else:
        screen.blit(cat2, (x, y-50))


    screen.blit(ts_im, [t1_p[0], t1_p[1]+100])
    screen.blit(ts_im2, [t1_p[0], t1_p[1]-100-500])

    screen.blit(ts_im, [t2_p[0], t2_p[1]+100])
    screen.blit(ts_im2, [t2_p[0], t2_p[1]-100-500])

    screen.blit(ts_im, [t3_p[0], t3_p[1]+100])
    screen.blit(ts_im2, [t3_p[0], t3_p[1]-100-500])

    screen.blit(text, (20, 0))

    if not is_game_over:
        if t1_p[0] <= 0-125:
            t1_p = [1060,ran(100, 500)]
            wow+=1
            text = f1.render(str(wow), True, (0, 0, 0))
        if t2_p[0] <= 0-125:
            t2_p = [1060,ran(100, 500)]
            wow+=1
            text = f1.render(str(wow), True, (0, 0, 0))
        if t3_p[0] <= 0-125:
            t3_p = [1060,ran(100, 500)]
            wow+=1
            text = f1.render(str(wow), True, (0, 0, 0))

        t1_p = [t1_p[0] - 10, t1_p[1]]
        t2_p = [t2_p[0] - 10, t2_p[1]]
        t3_p = [t3_p[0] - 10, t3_p[1]]

        v_y -= 1
        y -= v_y

        if ((t2_p[1]+100 in [(y+i) for i in range(1,41+1)]) or (t2_p[1]+200 in [(y+i) for i in range(1,41+1)]) or (t2_p[1]+300 in [(y+i) for i in range(1,41+1)]) or (t2_p[1]+400 in [(y+i) for i in range(1,41+1)]) or (t2_p[1]+500 in [(y+i) for i in range(1,41+1)]) or (t2_p[1]+600 in [(y+i) for i in range(1,41+1)]) or (t2_p[1]+700 in [(y+i) for i in range(1,41+1)])) and t2_p[0]+50 in [(x+i) for i in range(1,109+1)]:
            is_game_over = True
        if ((t2_p[1]-100-500 in [(y+i) for i in range(1,41+1)]) or (t2_p[1]-100-400 in [(y+i) for i in range(1,41+1)]) or (t2_p[1]-100-300 in [(y+i) for i in range(1,41+1)]) or (t2_p[1]-100-200 in [(y+i) for i in range(1,41+1)]) or (t2_p[1]-100-100 in [(y+i) for i in range(1,41+1)]) or (t2_p[1]-100 in [(y+i) for i in range(1,41+1)])) and t2_p[0]+50 in [(x+i) for i in range(1,109+1)]:
            is_game_over = True
        if ((t1_p[1]+100 in [(y+i) for i in range(1,41+1)]) or (t1_p[1]+200 in [(y+i) for i in range(1,41+1)]) or (t1_p[1]+300 in [(y+i) for i in range(1,41+1)]) or (t1_p[1]+400 in [(y+i) for i in range(1,41+1)]) or (t1_p[1]+500 in [(y+i) for i in range(1,41+1)]) or (t1_p[1]+600 in [(y+i) for i in range(1,41+1)]) or (t1_p[1]+700 in [(y+i) for i in range(1,41+1)])) and t1_p[0]+50 in [(x+i) for i in range(1,109+1)]:
            is_game_over = True
        if ((t1_p[1]-100-500 in [(y+i) for i in range(1,41+1)]) or (t1_p[1]-100-400 in [(y+i) for i in range(1,41+1)]) or (t1_p[1]-100-300 in [(y+i) for i in range(1,41+1)]) or (t1_p[1]-100-200 in [(y+i) for i in range(1,41+1)]) or (t1_p[1]-100-100 in [(y+i) for i in range(1,41+1)]) or (t1_p[1]-100 in [(y+i) for i in range(1,41+1)])) and t1_p[0]+50 in [(x+i) for i in range(1,109+1)]:
            is_game_over = True
        if ((t3_p[1]+100 in [(y+i) for i in range(1,41+1)]) or (t3_p[1]+200 in [(y+i) for i in range(1,41+1)]) or (t3_p[1]+300 in [(y+i) for i in range(1,41+1)]) or (t3_p[1]+400 in [(y+i) for i in range(1,41+1)]) or (t3_p[1]+500 in [(y+i) for i in range(1,41+1)]) or (t3_p[1]+600 in [(y+i) for i in range(1,41+1)]) or (t3_p[1]+700 in [(y+i) for i in range(1,41+1)])) and t3_p[0]+50 in [(x+i) for i in range(1,109+1)]:
            is_game_over = True
        if ((t3_p[1]-100-500 in [(y+i) for i in range(1,41+1)]) or (t3_p[1]-100-400 in [(y+i) for i in range(1,41+1)]) or (t3_p[1]-100-300 in [(y+i) for i in range(1,41+1)]) or (t3_p[1]-100-200 in [(y+i) for i in range(1,41+1)]) or (t3_p[1]-100-100 in [(y+i) for i in range(1,41+1)]) or (t3_p[1]-100 in [(y+i) for i in range(1,41+1)])) and t3_p[0]+50 in [(x+i) for i in range(1,109+1)]:
            is_game_over = True
        
        if y+50 >= 600:
            is_game_over = True
        if y <= 0:
            is_game_over = True
        



    else:
        screen.blit(game_over_img, (0, 0))
    

    pygame.display.flip()
pygame.quit()