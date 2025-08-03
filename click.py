import pygame

pygame.init()
# Код, описывающий окно программы
width = 800  # Ширина окна
height = 800  # Высота окна
screen = pygame.display.set_mode([width, height])

# Создаём контроль FPS
clock = pygame.time.Clock()  # Создаём таймер
FPS = 30  # Устанавливаем нужное значение FPS

# Игровые переменные, если надо, описываем в этом блоке

# Игровой цикл и флаг выполнения программы
game_run = True
while game_run:
    # БЛОК ОБРАБОТКИ СОБЫТИЙ ИГРЫ
    for event in pygame.event.get():
        if event.type == pygame.QUIT:  # Закрыли окно?
            game_run = False
        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:
                pygame.draw.circle(screen, (255,0,0), event.pos, 20)
                pygame.display.update()
            elif event.button == 3:
                pygame.draw.circle(screen, (0,0,255), event.pos, 20)
                pygame.draw.rect(screen, (0,255,0),(event.pos[0] - 10, event.pos[1] - 10, 20, 20))
                pygame.display.update()
            elif event.button == 2:
                screen.fill((255,255,255))
                pygame.display.update()

    # Отображение нарисованных объектов
    pygame.display.flip()

    # Контроль FPS
    clock.tick(FPS)

pygame.quit()