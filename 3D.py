import pygame
import random
from screeninfo import get_monitors

pygame.init()
# Код, описывающий окно программы
width = get_monitors()[0].width  # Ширина окна
height = get_monitors()[0].height  # Высота окна
screen = pygame.display.set_mode([width, height])

# Создаём контроль FPS
clock = pygame.time.Clock()  # Создаём таймер
FPS = 30  # Устанавливаем нужное значение FPS

# Игровые переменные, если надо, описываем в этом блоке
circle_num = 3000

circle_rad = []
for i in range(circle_num):
    circle_rad.append(random.randint(20,300)/10)

y = []             
x = []
for i in range(circle_num):
    y.append(random.randint(0,height))
for i in range(circle_num):
    x.append((random.randint(0,width)))

xx = []
yy = []
for i in range(circle_num):
    xx.append(random.randint(-150,150)/100)
for i in range(circle_num):
    yy.append(random.randint(-150,150)/100)


a = 1

add_color = (random.randint(0,100),random.randint(0,100),random.randint(0,100))
color_circle = []
for i in range(circle_num):
    color_circle.append((random.randint(0,155)+add_color[0],random.randint(0,155)+add_color[1],random.randint(0,155)+add_color[2]))

# Игровой цикл и флаг выполнения программы
game_run = True
while game_run:

    # БЛОК ОБРАБОТКИ СОБЫТИЙ ИГРЫ
    for i in pygame.event.get():
        if i.type == pygame.QUIT:  # Закрыли окно?
            game_run = False
        if i.type == pygame.KEYDOWN:
            if pygame.key.get_pressed()[pygame.K_SPACE]:
                add_color = (random.randint(0,150),random.randint(0,150),random.randint(0,150))
                color_circle = []
                for i in range(circle_num):
                    color_circle.append((random.randint(0,105)+add_color[0],random.randint(0,105)+add_color[1],random.randint(0,105)+add_color[2]))

                y =  [random.randint(0,height)] * circle_num
                x =  [random.randint(0,width)] * circle_num

                xx = []
                yy = []
                for i in range(circle_num):
                    xx.append(random.randint(-150,150)/100)
                for i in range(circle_num):
                    yy.append(random.randint(-150,150)/100)



    screen.fill((0,0,0))

    for i in range(circle_num):
        if  (x[i] >= width - circle_rad[i]):
            xx[i] = -1 * random.randint(90,100)/100
        if (x[i] <= circle_rad[i]):
            xx[i] = 1 * random.randint(90,100)/100

        if (y[i] >= height - circle_rad[i]):
            yy[i] = -1 * random.randint(90,100)/100
        if (y[i] <= circle_rad[i]):
            yy[i] = 1 * random.randint(90,100)/100

        x[i]+=10*xx[i]
        y[i]+=10*yy[i]
        pygame.draw.circle(screen,(color_circle[i]),(x[i],y[i]),circle_rad[i])
    
    pygame.display.flip()


    # if a % FPS == 0:
    #     add_color = (random.randint(0,100),random.randint(0,100),random.randint(0,100))
    #     color_circle = []
    #     for i in range(circle_num):
    #         color_circle.append((random.randint(0,155)+add_color[0],random.randint(0,155)+add_color[1],random.randint(0,155)+add_color[2]))
    
    # Контроль FPS
    a+=1
    clock.tick(FPS)
    

pygame.quit()