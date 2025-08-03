import pygame
import random

class Ball:
    def __init__(self, screen, FPS, bg_color, color, x, y, rad, x_sp, y_sp):
        self.screen = screen
        self.color = color
        self.bg_color = bg_color
        self.x = x
        self.y = y
        self.rad = rad
        self.x_sp = x_sp
        self.y_sp = y_sp
        self.FPS = FPS

        self.randommer = [90, 100]
        self.speed = 10
    
    
    def get_x(self):
        return self.x
    def get_y(self):
        return self.y
    def get_color(self):
        return self.color
    def get_bg_color(self):
        return self.bg_color
    def get_rad(self):
        return self.rad
    def get_x_sp(self):
        return self.x_sp
    def get_y_sp(self):
        return self.y_sp
    def get_randommer(self):
        return self.randommer
    def get_speed(self):
        return self.speed
    

    def set_pos(self, x, y):
        self.x = x
        self.y = y
    def set_color(self, color):
        self.color = color
    def set_bg_color(self, col):
        self.bg_color = col
    def set_rad(self, rad):
        self.rad = rad
    def set_x_sp(self, speed):
        self.x_sp = speed
    def set_y_sp(self, speed):
        self.y_sp = speed
    def set_randommer(self, randommer_min, randommer_max):
        self.randommer = [randommer_min, randommer_max]
    def set_speed(self, speed):
        self.speed = speed
    def set_FPS(self, FPS):
        self.FPS = FPS
    def set_screen(self, screen):
        self.screen = screen



class start(Ball):
    def __init__(self, balls):
        game_run = True
        width_w, height_w = balls[0].screen.get_size()
        clock = pygame.time.Clock()
        FPS = balls[0].FPS
        while game_run:
            for i in pygame.event.get():
                if i.type == pygame.QUIT:
                    game_run = False
                    
            for i in balls:
                i.screen.fill(balls[0].bg_color)
            for i in range(len(balls)):
                if  (balls[i].x >= width_w - balls[i].rad):
                    balls[i].x_sp = -1 * random.randint(balls[i].randommer[0],balls[i].randommer[1])/balls[i].randommer[1]
                if (balls[i].x <= balls[i].rad):
                    balls[i].x_sp = 1 * random.randint(balls[i].randommer[0],balls[i].randommer[1])/balls[i].randommer[1]

                if (balls[i].y >= height_w - balls[i].rad):
                    balls[i].y_sp = -1 * random.randint(balls[i].randommer[0],balls[i].randommer[1])/balls[i].randommer[1]
                if (balls[i].y <= balls[i].rad):
                    balls[i].y_sp = 1 * random.randint(balls[i].randommer[0],balls[i].randommer[1])/balls[i].randommer[1]

                balls[i].x += balls[i].speed * balls[i].x_sp
                balls[i].y += balls[i].speed * balls[i].y_sp

                pygame.draw.circle(balls[i].screen,(balls[i].color),(balls[i].x, balls[i].y), balls[i].rad)

            pygame.display.flip()

            clock.tick(FPS)