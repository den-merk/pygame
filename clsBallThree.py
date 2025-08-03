# import pygame
import random
import math

class Ball:
    def __init__(self, screen, color, x, y, rad, ang, speed=10, width_c=0, randommer=[-1, 1, 1]):
        self.screen = screen
        self.color = color
        self.x = x
        self.y = y
        self.rad = rad
        self.ang = ang


        self.width_c = width_c
        self.randommer = randommer
        self.speed = speed

    
    
    def get_x(self):
        return self.x
    def get_y(self):
        return self.y
    def get_color(self):
        return self.color
    def get_rad(self):
        return self.rad
    def get_ang(self):
        return self.ang
    def get_randommer(self):
        return self.randommer
    def get_speed(self):
        return self.speed
    def get_width(self):
        return self.width_c
    

    def set_pos(self, x, y):
        self.x = x
        self.y = y
    def set_color(self, color):
        self.color = color
    def set_rad(self, rad):
        self.rad = rad
    def set_ang(self, ang):
        self.ang = ang
    def set_width(self, width):
        self.width_c = width

    def set_randommer(self, randommer_min, randommer_max, division = 1):
        if division != 0:
            self.randommer = (randommer_min, randommer_max, division)
        else:
            self.randommer = (randommer_min, randommer_max, 1)
    def set_speed(self, speed):
        self.speed = speed
    def set_screen(self, screen):
        self.screen = screen
    



class reloader:
    def __init__(self, pg):

        self.pg = pg

    def reload(self, balls):
        width_w, height_w = [], []
        for i in range(len(balls)):
            width_w.append(balls[i].screen.get_size()[0])
            height_w.append(balls[i].screen.get_size()[1])
                    


        for i in range(len(balls)):
            if (balls[i].x >= width_w[i] - balls[i].rad):
                balls[i].ang = 180 + (360 - balls[i].ang)     #+ random.randint(balls[i].randommer[0], balls[i].randommer[1]) / balls[i].randommer[2]
                
            if (balls[i].x <= balls[i].rad):
                balls[i].ang = 360 - (balls[i].ang - 180)     #+ random.randint(balls[i].randommer[0], balls[i].randommer[1]) / balls[i].randommer[2]

            if (balls[i].y >= height_w[i] - balls[i].rad):
                balls[i].ang = 0 + (360 - balls[i].ang)       #+ random.randint(balls[i].randommer[0], balls[i].randommer[1]) / balls[i].randommer[2]
            if (balls[i].y <= balls[i].rad):
                balls[i].ang = 360 - (0 + balls[i].ang)       #+ random.randint(balls[i].randommer[0], balls[i].randommer[1]) / balls[i].randommer[2]


            balls[i].x += balls[i].speed * math.cos(math.radians(balls[i].ang))
            balls[i].y += balls[i].speed * math.sin(math.radians(balls[i].ang))

            self.pg.draw.circle(balls[i].screen,(balls[i].color),(balls[i].x, balls[i].y), balls[i].rad, int(balls[i].width_c))

        

    
