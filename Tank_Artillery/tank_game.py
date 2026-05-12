import pygame
import math
from pygame import mixer
from pygame.examples.music_drop_fade import volume

pygame.init()

# Window setup
WIDTH, HEIGHT = 800, 600
win = pygame.display.set_mode((WIDTH, HEIGHT), pygame.SCALED | pygame.DOUBLEBUF | pygame.HWSURFACE, vsync=1)
pygame.display.set_caption("Tank Game")

# Constants
G = 0.17
FPS = 60
Tank_WIDTH, Tank_HEIGHT = 25, 25
Tank_SPEED = 5
Wall_X, Wall_Y = 375, 325
Wall_WIDTH, Wall_HEIGHT = 50, 200
green = (0, 255, 0)
blue = (0, 0, 128)
font = pygame.font.Font('freesansbold.ttf', 32)

class Tank:
    def __init__(self, x, color):
        self.x = x
        self.y = 500
        self.color = color
        self.width = Tank_WIDTH
        self.height = Tank_HEIGHT

    def move(self, x):
        self.x += x

    def draw(self):
        pygame.draw.rect(win, self.color, [self.x, self.y, self.width, self.height])

    def collide(self, x):
        self.x -= x

class Bullet:
    def __init__(self, x, y, vel_x, vel_y):
        self.x = x
        self.y = y
        self.vel_x = vel_x
        self.vel_y = vel_y

    def draw(self):
        pygame.draw.rect(win, blue, [self.x, self.y, 7, 7])

    def move(self):
        self.vel_y += G
        self.y += self.vel_y
        self.x += self.vel_x

def main():
    tank1 = Tank(50, (255, 0, 0))
    tank2 = Tank(735, (0, 0, 250))
    bullets = []
    running = True
    mixer.init()
    a = 0
    mixer.music.load("Fights.mp3")
    mixer.music.set_volume(0.1)
    fire = pygame.mixer.Sound(file = "fire.mp3")
    fire.set_volume(.5)
    mixer.music.play()
    moving = pygame.mixer.Sound(file = "moving.mp3")
    moving.set_volume(.13)
    clock = pygame.time.Clock()

    # Game state
    player_move = 1
    temp = False
    delay = False
    power = 0
    angle = 0
    tank1_health = 100
    tank2_health = 100
    while running:
        clock.tick(FPS)

        mouse_pos = pygame.mouse.get_pos()
        keys = pygame.key.get_pressed()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            if not delay:
                if player_move == 1:
                    if event.type == pygame.MOUSEBUTTONDOWN:
                        temp = True
                    elif event.type == pygame.MOUSEBUTTONUP:
                        dx = mouse_pos[0] - (tank1.x + Tank_WIDTH / 2)
                        dy = mouse_pos[1] - tank1.y
                        bullets.append(Bullet(tank1.x + Tank_WIDTH / 2, tank1.y, dx * power / 20, dy * power / 20))
                        power = 0
                        angle = 0
                        delay = True
                        temp = False
                        fire.play()

                elif player_move == 2:
                    if event.type == pygame.MOUSEBUTTONDOWN:
                        temp = True
                    elif event.type == pygame.MOUSEBUTTONUP:
                        dx = mouse_pos[0] - (tank2.x + Tank_WIDTH / 2)
                        dy = mouse_pos[1] - tank2.y
                        bullets.append(Bullet(tank2.x + Tank_WIDTH / 2, tank2.y, dx * power / 20, dy * power / 20))
                        power = 0
                        angle = 0
                        delay = True
                        temp = False
                        fire.play()

        # Movement controls
        if not delay:
            if player_move == 1:
                if keys[pygame.K_d]:
                    tank1.move(Tank_SPEED)
                    a +=1
                    if a==1:
                        moving.play()


                elif keys[pygame.K_a]:
                    a+=1
                    tank1.move(-Tank_SPEED)
                    if a==1:
                        moving.play()
                else:
                    a= 0
                    moving.stop()

            elif player_move == 2:
                if keys[pygame.K_RIGHT]:
                    a+=1
                    tank2.move(Tank_SPEED)
                    if a==1:
                        moving.play()

                elif keys[pygame.K_LEFT]:
                    tank2.move(-Tank_SPEED)
                    a+=1
                    if a==1:
                        moving.play()
                else:
                    a=0
                    moving.stop()




        # Drawing
        win.fill((255, 255, 255))
        pygame.draw.rect(win, (21, 255, 0), [0, 525, 800, 100])
        pygame.draw.rect(win, (21, 255, 0), [Wall_X, Wall_Y, Wall_WIDTH, Wall_HEIGHT])

        # Tank-wall boundaries
        if tank1.x + Tank_WIDTH > Wall_X:
            tank1.collide(Tank_SPEED)
        elif tank1.x < 0:
            tank1.collide(-Tank_SPEED)

        if tank2.x < Wall_X + Wall_WIDTH:
            tank2.x += Tank_SPEED
        elif tank2.x + Tank_WIDTH > WIDTH:
            tank2.x -= Tank_SPEED

        # Aiming line
        if temp and not delay:
            if player_move == 1:
                pygame.draw.line(win, (255, 0, 0), (int(tank1.x + Tank_WIDTH / 2), int(tank1.y + Tank_WIDTH / 2)),
                                 mouse_pos, 5)
                power = math.sqrt((mouse_pos[0] - tank1.x) ** 2 + (mouse_pos[1] - tank1.y) ** 2) / 500
                dx2 = mouse_pos[0] - (tank1.x + Tank_WIDTH / 2)
                dy2 = mouse_pos[1] - (tank1.y + Tank_HEIGHT / 2)
            else:
                pygame.draw.line(win, (255, 0, 0), (int(tank2.x + Tank_WIDTH / 2), int(tank2.y + Tank_WIDTH / 2)),
                                 mouse_pos, 5)
                power = math.sqrt((mouse_pos[0] - tank2.x) ** 2 + (mouse_pos[1] - tank2.y) ** 2) / 500
                dx2 =  (tank2.x + Tank_WIDTH / 2) - mouse_pos[0]
                dy2 = -((tank2.y + Tank_HEIGHT / 2) - mouse_pos[1])

            angle = math.atan2(-dy2, dx2) * 57.2957795
            if power > 1:
                power = 1

        # Bullet logic
        for bullet in bullets[:]:
            bullet.draw()
            bullet.move()
            bullet_rect = pygame.Rect(bullet.x, bullet.y, 7, 7)
            tank1_rect = pygame.Rect(tank1.x, tank1.y, Tank_WIDTH, Tank_HEIGHT)
            tank2_rect = pygame.Rect(tank2.x, tank2.y, Tank_WIDTH, Tank_HEIGHT)

            if bullet_rect.colliderect(tank2_rect) and player_move == 1:
                bullets.remove(bullet)
                tank2_health -= 20
                delay = False
                player_move = 2
            elif bullet_rect.colliderect(tank1_rect) and player_move == 2:
                bullets.remove(bullet)
                tank1_health -= 20
                delay = False
                player_move = 1
            elif (bullet.x + 7 > Wall_X and bullet.x < Wall_X + Wall_WIDTH and bullet.y + 5 > Wall_Y) or bullet.y + 7 > 525:
                bullets.remove(bullet)
                delay = False
                player_move = 2 if player_move == 1 else 1  # switch turn
            elif (bullet.x > WIDTH or bullet.x < 0 or bullet.y < 0 ):
                bullets.remove(bullet)
                delay = False
                player_move = 2 if player_move == 1 else 1

        tank1.draw()
        tank2.draw()

        # HUD
        pygame.draw.rect(win, (255,0,0), [WIDTH - tank2_health *2  - 25, 545, tank2_health *2, 20])
        pygame.draw.rect(win, (255, 0, 0),  [25, 545, tank1_health * 2, 20])
        text = font.render("Power: " + str(int(power * 100)), True, green, blue)
        text2 = font.render("Angle: " + str(int(angle)), True, green, blue)
        win.blit(text, (10, 10))
        win.blit(text2, (10, 60))

        pygame.display.update()
        if tank1_health <= 0 or tank2_health <= 0 :
            print("Game Over")

    pygame.quit()
if __name__ == "__main__":
    main()
