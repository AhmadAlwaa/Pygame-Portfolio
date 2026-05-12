from random import randint

from idlelib.sidebar import temp_enable_text_widget

import pygame
import math
import random
pygame.init()
WIDTH, HEIGHT = 800, 600
win = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Gravity Game")
PLANET_MASS = 100
SHIP_MASS = None
G = 10
FPS = 60
PLANET_SIZE = 50
SHIP_SIZE = 5
VEL_SCALE = 100
BG = pygame.transform.scale(pygame.image.load("background.jpg"),(WIDTH, HEIGHT))
PLANET = pygame.transform.scale(pygame.image.load("jupiter.png"), (PLANET_SIZE *2, PLANET_SIZE *2))
WHITE = (255, 255, 255)
BLUE = (0, 0, 255)

class Planet:
    def __init__(self, x, y, mass):
        self.x = x
        self.y = y
        self.mass = mass
    def draw(self):
        win.blit(PLANET, (self.x - PLANET_SIZE, self.y - PLANET_SIZE))

class Spacecraft:
    def __init__(self, x, y, vel_x, vel_y, mass, colour):
        self.x = x
        self.y = y
        self.vel_x = vel_x
        self.vel_y = vel_y
        self.mass = mass
        self.colour = colour

    def draw(self):
        pygame.draw.circle(win, self.colour, (int(self.x), int(self.y)), SHIP_SIZE)

    def move(self,planet = None):
        distance = math.sqrt((self.x - planet.x)**2 + (self.y - planet.y)**2)
        force = (G* self.mass * planet.mass) / distance**2
        acceleration = force / self.mass
        angle = math.atan2(planet.y - self.y, planet.x - self.x)
        acceleration_x = acceleration * math.cos(angle)
        acceleration_y = acceleration * math.sin(angle)
        self.vel_x += acceleration_x
        self.vel_y += acceleration_y
        self.x += self.vel_x
        self.y += self.vel_y
def create_ship(location, mouse,colour):
    t_x, t_y = location
    m_x, m_y = mouse
    vel_x = (m_x - t_x) /VEL_SCALE
    vel_y = (m_y - t_y) / VEL_SCALE
    obj = Spacecraft(t_x, t_y, vel_x, vel_y, randint(5,50), colour)
    return obj

def main():
    running = True
    clock = pygame.time.Clock()
    objects = []
    temp_obj_pos = None
    planet = Planet(WIDTH //2, HEIGHT // 2, PLANET_MASS)
    while running:
        clock.tick(FPS)
        mouse_pos = pygame.mouse.get_pos()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.MOUSEBUTTONDOWN:
                if temp_obj_pos:
                    t_x, t_y = temp_obj_pos
                    obj = create_ship(temp_obj_pos, mouse_pos, colour)
                    objects.append(obj)
                    temp_obj_pos = None
                else:
                    temp_obj_pos = mouse_pos
                    colour = randint(0, 255), randint(0, 255), randint(0, 255)
        win.blit(BG, (0, 0))
        if temp_obj_pos:
            pygame.draw.line(win, WHITE, temp_obj_pos, mouse_pos, 5)
            pygame.draw.circle(win, colour , temp_obj_pos, SHIP_SIZE)
        for obj in objects:
            obj.draw()
            obj.move(planet)
            off_screen = obj.x <0 or obj.x > WIDTH or obj.y <0 or obj.y > HEIGHT
            collision = math.sqrt((obj.x - planet.x)**2 + (obj.y - planet.y)**2) <= PLANET_SIZE
            if off_screen or collision:
                objects.remove(obj)
        planet.draw()
        pygame.display.update()
    pygame.quit()
if __name__ == "__main__":
    main()