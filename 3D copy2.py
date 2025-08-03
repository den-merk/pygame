import pygame
from clsBallThree import *
from screeninfo import get_monitors

pygame.init()
# Код, описывающий окно программы
width = get_monitors()[0].width  # Ширина окна
height = get_monitors()[0].height  # Высота окна
screen = pygame.display.set_mode([width, height])

balls = []
for i in range(1000):
    balls.append(Ball(screen, (0,255,0), 500, 500, 20, i*(360/1000)))
    balls[i].set_randommer(0,0,0)

clock = pygame.time.Clock()  # Создаём таймер
FPS = 60  # Устанавливаем нужное значение FPS
rder = reloader(pygame)

game_run = True
while game_run:
    for i in pygame.event.get():
        if i.type == pygame.QUIT:  # Закрыли окно?
            game_run = False
    
    screen.fill((0,0,0))
    rder.reload(balls)

    # for i in range(len(balls)):
    #     pygame.draw.line(screen,(0,255,0),(balls[i].get_x(), balls[i].get_y()), (balls[i-1].get_x(), balls[i-1].get_y()),width=10)


    pygame.display.flip()

    clock.tick(FPS)

