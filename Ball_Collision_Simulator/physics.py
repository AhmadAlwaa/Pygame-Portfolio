import pygame
from random import randint
import math
import random

# Initialize
pygame.init()
WIDTH, HEIGHT = 800, 600
win = pygame.display.set_mode((WIDTH, HEIGHT), pygame.SCALED | pygame.DOUBLEBUF | pygame.HWSURFACE, vsync=1)
pygame.display.set_caption("Physics Simulation")

# Constants
G = 0.5
ELASTICITY = 0.4
FPS = 60

class Ball:
    def __init__(self, x, y, color, radius):
        self.x = x
        self.y = y
        self.vel_x = 0
        self.vel_y = 0
        self.color = color
        self.radius = radius

    def draw(self):
        pygame.draw.circle(win, self.color, (int(self.x), int(self.y)), self.radius)

    def move(self):
        self.vel_y += G
        self.x += self.vel_x
        self.y += self.vel_y

    def wall_collide(self):
        if self.x - self.radius < 0:
            self.x = self.radius
            self.vel_x = -self.vel_x * ELASTICITY
        elif self.x + self.radius > WIDTH:
            self.x = WIDTH - self.radius
            self.vel_x = -self.vel_x * ELASTICITY

        if self.y - self.radius < 0:
            self.y = self.radius
            self.vel_y = -self.vel_y * ELASTICITY
        elif self.y + self.radius > HEIGHT:
            self.y = HEIGHT - self.radius
            self.vel_y = -self.vel_y * ELASTICITY


def resolve_collision(ball1, ball2):
    dx = ball2.x - ball1.x
    dy = ball2.y - ball1.y
    distance = math.hypot(dx, dy)

    if distance == 0:
        return None

    overlap = (ball1.radius + ball2.radius) - distance
    if overlap > 0:
        # Normalize direction
        nx = dx / distance
        ny = dy / distance

        # Push balls apart based on their radius proportion
        total_radius = ball1.radius + ball2.radius
        ball1.x -= nx * (overlap * ball2.radius / total_radius)
        ball1.y -= ny * (overlap * ball2.radius / total_radius)
        ball2.x += nx * (overlap * ball1.radius / total_radius)
        ball2.y += ny * (overlap * ball1.radius / total_radius)

        # Relative velocity
        rvx = ball2.vel_x - ball1.vel_x
        rvy = ball2.vel_y - ball1.vel_y

        # Velocity along normal
        vel_along_normal = rvx * nx + rvy * ny
        if vel_along_normal > 0:
            return None

        # Impulse (equal mass)
        impulse = -(1 + ELASTICITY) * (vel_along_normal / 2)
        impulse_x = impulse * nx
        impulse_y = impulse * ny

        ball1.vel_x -= impulse_x
        ball1.vel_y -= impulse_y
        ball2.vel_x += impulse_x
        ball2.vel_y += impulse_y

        if ball1.radius == ball2.radius:
            return "merge"

    return None


def main():
    running = True
    clock = pygame.time.Clock()
    balls = []

    while running:
        clock.tick(FPS)
        win.fill((255, 255, 255))

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.MOUSEBUTTONDOWN:
                x, y = pygame.mouse.get_pos()
                radius = random.choice([25, 30, 35, 40, 45, 50])
                color = (randint(0, 255), randint(0, 255), randint(0, 255))
                balls.append(Ball(x, y, color, radius))

        for ball in balls:
            ball.move()
            ball.wall_collide()

        to_remove = set()
        for i in range(len(balls)):
            for j in range(i + 1, len(balls)):
                if j in to_remove or i in to_remove:
                    continue
                result = resolve_collision(balls[i], balls[j])
                if result == "merge":
                    balls[i].radius += balls[j].radius
                    to_remove.add(j)

        # Remove merged balls
        balls = [b for idx, b in enumerate(balls) if idx not in to_remove]

        for ball in balls:
            ball.draw()

        pygame.display.update()

    pygame.quit()

if __name__ == "__main__":
    main()
