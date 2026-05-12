import pygame
from random import randint
import math
import random
pygame.init()
WIDTH, HEIGHT = 800, 600
win = pygame.display.set_mode((WIDTH, HEIGHT), pygame.SCALED | pygame.DOUBLEBUF | pygame.HWSURFACE, vsync=1)
pygame.display.set_caption("Clicking")
font = pygame.font.SysFont('arial.ttf', 32)
button = pygame.image.load("button.png")
button  = pygame.transform.smoothscale(button, (278,116))
FPS = 60
leaderboard = []
target_radius = 30
class Target():
    def __init__(self):
        self.radius = target_radius
        self.x = randint(0 + target_radius,WIDTH - target_radius)
        self.y = randint(0 + target_radius + 50,HEIGHT - target_radius)
        self.color = (255,0,0)
    def distance(self, x ,y):
        return math.sqrt((x - self.x) ** 2 + (y - self.y) ** 2)
    def randomize(self):
        self.x = randint(0 + target_radius,WIDTH - target_radius)
        self.y = randint(0 + target_radius +50,HEIGHT - target_radius)
    def draw(self):
        pygame.draw.circle(win, self.color, (self.x, self.y), self.radius)
def readingFile():
    leaderboard.clear()  # Avoid duplicates when function is called multiple times
    try:
        with open("leaderBoard.txt", "r") as file:
            for line in file:
                line = line.strip()
                if line.isdigit() or line.replace(".", "", 1).isdigit():
                    leaderboard.append(float(line))
    except FileNotFoundError:
        open("leaderBoard.txt", "w").close()  # Create file if not found

def writingFile(time):
    leaderboard.append(time)
    leaderboard.sort()  # Lower time is better
    leaderboard[:] = leaderboard[:5]  # Keep only top 5
    with open("leaderBoard.txt", "w") as file:
        for entry in leaderboard:
            file.write(f"{entry}\n")

def main():
    running = True
    score = 0
    clock = pygame.time.Clock()
    start_game = False
    start_time = 0
    target = Target()
    readingFile()
    while running:
        clock.tick(FPS)
        if start_game == True:
            time = (pygame.time.get_ticks() - start_time)/1000
            mouse_pos = pygame.mouse.get_pos()
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                if target.distance(mouse_pos[0], mouse_pos[1]) < target_radius:
                    target.color = (0,255,255)
                    if event.type == pygame.MOUSEBUTTONDOWN:
                        target.color = (255, 0, 0)
                        score += 1
                        target.randomize()
                else:
                    target.color = (255, 0, 0)


            win.fill((255, 255, 255))
            score_text = font.render("SCORE: " + str(score), True, (0,0,0))
            time_text = font.render("TIME: " + str(round(time,2)), True, (0,0,0))
            win.blit(score_text, score_text.get_rect(center = (WIDTH//2, 20)))
            win.blit(time_text, time_text.get_rect(center=(WIDTH // 2, 50)))
            target.draw()
            if score == 10:
                print("Your time is: " + str(round(time,2)))
                print("Clicks per second:" + str(round(score / (time),2)))
                print("---------------")
                writingFile(time)
                running = False
        else:
            mouse_pos = pygame.mouse.get_pos()

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                if event.type == pygame.MOUSEBUTTONDOWN:
                    # Check if the button is clicked
                    if button.get_rect(center=(WIDTH // 2, HEIGHT // 2)).collidepoint(mouse_pos):
                        start_game = True
                        start_time = pygame.time.get_ticks()
            win.fill((255, 255, 255))
            win.blit(button, button.get_rect(center=(WIDTH // 2, HEIGHT // 2)))
        pygame.display.update()
    print("Top 5 Times")
    print("-----------")
    for i, t in enumerate(leaderboard, 1):
        print(f"{i}. Time: {t:.2f} seconds   " + str(round (score / t, 2)) + " clicks per second")
    pygame.quit()
if __name__ == '__main__':
    main()