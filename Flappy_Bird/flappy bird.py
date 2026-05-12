import pygame
from pygame.locals import *
import random

pygame.init()

#font
font = pygame.font.SysFont("Bauhaus 93", 60)
white = (255, 255, 255)

#varaibles
clock = pygame.time.Clock()
fps = 60
pipe_gap = 185
pipe_freq = 1500 #milli sec 
last_pipe = pygame.time.get_ticks() - pipe_freq
score = 0
pass_pipe = False

#screen
screen_width = 846
screen_height = 936
screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption('Flappy Bird')

#loading images (FIXED: Now using relative paths!)
bg = pygame.image.load("Flappy Bird Background.png")
ground = pygame.image.load("Ground.png")

def draw_text(text, font, text_col, x, y):
    img = font.render(text, True, text_col)
    screen.blit(img, (x, y))
    
#sprites
class Bird(pygame.sprite.Sprite):
    def __init__(self, x, y):
        pygame.sprite.Sprite.__init__(self)
        self.image = pygame.image.load("Flappy Bird 1.png")
        self.images = []
        self.index = 0 
        self.counter = 0
        for num in range (1, 4):
            img = pygame.image.load(f"Flappy Bird {num}.png")
            self.images.append(img)
        self.image = self.images[self.index]
        self.rect = self.image.get_rect()
        self.rect.center = [x, y]
        self.vel = 0
        self.pressed = False
        
    def update(self):
        if flying == True:
            #Grav
            self.vel += 0.5
            if self.vel > 8:
                self.vel = 8
            if self.rect.bottom < 768:
                self.rect.y += int(self.vel)
        
        if game_over == False:
            #jump
            key_pressed = pygame.key.get_pressed()
            if key_pressed[pygame.K_SPACE] and self.pressed == False:
                self.pressed = True
                self.vel = -10
            if key_pressed[pygame.K_SPACE] == False:
                self.pressed = False

            #handle the animation
            self.counter += 1
            flap_cooldown = 5
            if self.counter > flap_cooldown: 
                self.counter = 0
                self.index += 1
                if self.index >= len(self.images):
                    self.index = 0
            self.image = self.images[self.index]

            #rotation
            self.image = pygame.transform.rotate(self.images[self.index], self.vel *-2)

class Pipe(pygame.sprite.Sprite):
    def __init__(self, x, y, position):
        pygame.sprite.Sprite.__init__(self)
        self.image = pygame.transform.scale(pygame.image.load("pipe.png"), (410 * 0.3, 517 * 1))
        self.rect = self.image.get_rect()
        #position 1 is from the top -1 is from the bottom
        if position == 1: 
            self.image = pygame.transform.flip(self.image, False, True)
            self.rect.bottomleft = [x, y - int(pipe_gap / 2)]
        if position == -1:  
            self.rect.topleft = [x, y + int(pipe_gap / 2)] 
            
    def update(self):
        self.rect.x -= scroll_speed
        if self.rect.right < 0:
            self.kill()

bird_group = pygame.sprite.Group()
flappy = Bird(100, int(screen_height / 2))
bird_group.add(flappy)

pipe_group = pygame.sprite.Group()

#game variables
ground_scroll = 0
scroll_speed = 4
flying = False
game_over = False

run = True
while run:
    #quit
    start_game = pygame.key.get_pressed()
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False
        if start_game[pygame.K_SPACE] and flying == False and game_over == False:
            flying = True
            
    clock.tick(fps)    
    #screen
    screen.blit(bg, (0,0))

    #pipe
    pipe_group.draw(screen)

    screen.blit(ground, (ground_scroll,768))

    #score check
    if len(pipe_group) > 0:
        if bird_group.sprites()[0].rect.left > pipe_group.sprites()[0].rect.left \
        and bird_group.sprites()[0].rect.right < pipe_group.sprites()[0].rect.right\
        and pass_pipe == False:
            pass_pipe = True
        if pass_pipe == True:
            if bird_group.sprites()[0].rect.left > pipe_group.sprites()[0].rect.right:
                score += 1
                pass_pipe = False
                
    draw_text(str(score), font, white, int(screen_width / 2), 20)
    
    #collision
    if pygame.sprite.groupcollide(bird_group, pipe_group, False, False) or flappy.rect.top < 0:
        game_over = True

    if game_over == False and flying == True:
        #ground
        ground_scroll -= scroll_speed
        if abs(ground_scroll) > 35 : 
            ground_scroll = 0
        pipe_group.update()
        
        #generating pipes
        time_now = pygame.time.get_ticks()
        if time_now - last_pipe > pipe_freq:
            pipe_height = random.randint(-100, 100)
            btm_pipe = Pipe(screen_width, int(screen_height / 2) + pipe_height, -1)
            top_pipe = Pipe(screen_width, int(screen_height / 2) + pipe_height, 1)
            pipe_group.add(btm_pipe)
            pipe_group.add(top_pipe)
            last_pipe = time_now

    #checking if bird hit the ground
    if flappy.rect.bottom >= 768:
        game_over = True
        flying = False
        
    #bird
    bird_group.draw(screen)
    bird_group.update()
    pygame.display.update()

pygame.quit()