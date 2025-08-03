import numpy as np
import pygame
import math

def func_5(A, B):
    return (math.cos(B-A)) ** (math.sin(B*A)*1j)

pygame.init()
# Код, описывающий окно программы
width = 1000  # Ширина окна
height = 1000  # Высота окна
screen = pygame.display.set_mode([width, height])


def vis(A, f, step=1.0):
    x = []
    y = []
    for B in np.arange(0, A, step):
        v = f(A, B)
        x.append(v.real)
        y.append(v.imag)
    
    mxabs = max([i[0] ** 2 + i[1] ** 2 for i in zip(x, y)]) ** 0.5

    x = np.array(x)/ mxabs
    y = np.array(y)/ mxabs

    screen.fill((0,0,0))

    for i in range(len(x)):
        pygame.draw.circle(screen,(255,255,255),(x[i]*width/2.1+width*0.5, y[i]*height/2.1+height*0.5), 5)
    pygame.display.flip()


# Создаём контроль FPS
clock = pygame.time.Clock()  # Создаём таймер
FPS = 30  # Устанавливаем нужное значение FPS

www = 100
zzz = False

# Игровой цикл и флаг выполнения программы
game_run = True
while game_run:
    # БЛОК ОБРАБОТКИ СОБЫТИЙ ИГРЫ
    for i in pygame.event.get():
        if i.type == pygame.QUIT:  # Закрыли окно?
            game_run = False
        if i.type == pygame.KEYDOWN:
            if pygame.key.get_pressed()[pygame.K_SPACE]:
                zzz = not zzz
                if zzz:
                    FPS = 1
                else:
                    FPS = 60
    
    vis(www/100, func_5, 0.001)
    www+=1

    # Контроль FPS
    clock.tick(FPS)

pygame.quit()