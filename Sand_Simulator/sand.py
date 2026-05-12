import pygame
from simulation import Simulation
pygame.init()
WIDTH, HEIGHT = 800, 600
pygame.mouse.set_visible(False)
win = pygame.display.set_mode((WIDTH, HEIGHT), pygame.SCALED | pygame.DOUBLEBUF | pygame.HWSURFACE, vsync=1)
pygame.display.set_caption("Sand")
clock = pygame.time.Clock()
FPS = 120
GREY = (29,29,29)
CELL_SIZE = 6
simulation = Simulation(WIDTH, HEIGHT, CELL_SIZE)
while True:
    simulation.handle_controls()
    simulation.update()
    win.fill(GREY)
    simulation.draw(win)
    pygame.display.flip()
    clock.tick(FPS)