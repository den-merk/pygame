#---Импортируем библиотеку pygame---
import pygame
import math
#---Инциализация---
pygame.init()

clock = pygame.time.Clock()
#---Создание окна---
screen = pygame.display.set_mode((800, 600))

xy = [400, 300]

k = 1000
kl = 1

xy3 = [kl for _ in range(k)]
xy2 = [xy for _ in range(k)]
xy3new = []
if xy3new != []:
    xy3 = xy3new



r = len(xy2)-1

#---Главный игровой цикл---

def deegr(xy1, xy2):
    if (xy2[0]-xy1[0] == 0):
        return 0
    else:
        x = math.degrees(math.atan(((xy1[1]-xy2[1])/(xy1[0]-xy2[0]))))

        if x<=0:
            x += 180
        if xy2[1]<xy1[1]:
            x+=180

        return x
        # return math.degrees(math.atan(((max(xy1[1],xy2[1])-min(xy1[1],xy2[1]))/(max(xy1[0],xy2[0])-min(xy1[0],xy2[0])))))

run = True
while run:
    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            run = False
    screen.fill((0,0,0))


    # pygame.draw.circle(screen, (255,255,255), xy, 20)
    xy2[r] = pygame.mouse.get_pos()
    for i in range(r, 0, -1):
        dee = deegr(xy2[i], xy2[i-1])
        xy2[i-1] = (xy2[i][0]+math.cos(math.radians(dee))*xy3[i], xy2[i][1]+math.sin(math.radians(dee))*xy3[i])
    
    # dee = deegr(xy, xy2[0])
    # xy2[0] = (xy[0]+math.cos(math.radians(dee))*xy3[0], xy[1]+math.sin(math.radians(dee))*xy3[0])
    
    for i in range(0, r):
        dee = deegr(xy2[i], xy2[i+1])
        xy2[i+1] = (xy2[i][0]+math.cos(math.radians(dee))*xy3[i+1], xy2[i][1]+math.sin(math.radians(dee))*xy3[i+1])
    
    # pygame.draw.line(screen, (255,255,255), xy, xy2[0], 10)
    for i in range(0, r):
        pygame.draw.circle(screen, (255,255,255), xy2[i], i/20)
        # pygame.draw.line(screen, (255,255,255), xy2[i], xy2[i+1], 10)
    # pygame.draw.circle(screen, (255,255,255), xy2[r], 10)
        

    pygame.display.flip()
    clock.tick(30)
pygame.quit()