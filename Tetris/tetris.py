import pygame
import math
import random
from clicking_game import leaderboard

pygame.init()

WIDTH, HEIGHT = 750, 750
cell_size = 50
FPS = 60
side_width = 200
time_interval = 500
win = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Tetris")
gravity = pygame.USEREVENT + 1
time_increase = pygame.USEREVENT + 2
clear_board =pygame.USEREVENT + 3
slow_down = pygame.USEREVENT + 4
game_state = 'BLOCK_FALLING'
game_over = False
blocks = []
leaderboard = {}
font = pygame.font.Font('freesansbold.ttf', 25)
block_list = ['L_SHAPE', 'FLAT_SHAPE', 'BLOCK_SHAPE', 'L_SHAPE2', 'Z_SHAPE', 'Z_SHAPE2', 'MOUNT', 'T_SHAPE', 'PLUS_SHAPE']
class Grid:
    def __init__(self, width, height, cell_size):
        self.rows = height // cell_size
        self.cols = (width -side_width) // cell_size
        self.cell_size = cell_size
        self.color_index = 255
        self.factor = -1
        self.cells = [[None for _ in range(self.cols)] for _ in range(self.rows)]
    def draw(self, window):
        self.color_index = self.color_index + self.factor
        if self.color_index <=0:
            self.factor = 1
        elif self.color_index >= 255:
            self.factor = -1
        for row in range(self.rows):
            for col in range(self.cols):
                pygame.draw.rect(window, (0, 0, 0),
                                 (col * self.cell_size, row * self.cell_size, self.cell_size, self.cell_size))
                pygame.draw.rect(window, (55, 55, 55),
                                 (col * self.cell_size, row * self.cell_size, self.cell_size - 1, self.cell_size - 1))
                if self.cells[row][col] == 'CLEAR_POWERUP':
                    gradientRect(window, (self.color_index, 107, 107), (self.color_index/2, self.color_index, 50), pygame.Rect(col*self.cell_size, row*self.cell_size, self.cell_size-1,self.cell_size-1))
                elif self.cells[row][col] == 'SLOW_POWERUP':
                    gradientRect(window, (155, self.color_index/3, 155), (255, self.color_index, 50),
                                 pygame.Rect(col * self.cell_size, row * self.cell_size, self.cell_size - 1,
                                             self.cell_size - 1))
    def clear(self):
        self.cells = [[None for _ in range(self.cols)] for _ in range(self.rows)]

    def clear_powerup(self):
        while True:
            row = random.randint(3, self.rows - 1)
            col = random.randint(0, self.cols - 1)
            if all(self.cells[row][cols] is None for cols in range(self.cols)):
                self.cells[row][col] = 'CLEAR_POWERUP'
                break
    def slow_powerup(self):
        while True:
            row = random.randint(3, self.rows - 1)
            col = random.randint(0, self.cols - 1)
            if all(self.cells[row][cols] is None for cols in range(self.cols)):
                self.cells[row][col] = 'SLOW_POWERUP'
                break

class Blocks:
    def __init__(self):
        self.pos = []
        self.color = None
        self.y_offset = 0
        self.x_offset = 0
        self.rotate = [[]]
        self.rotated_state = 0
    def l_shape(self):
        self.pos = [(3, -1 ), (3, 0 ), (4, 0 ), (5, 0)]
        self.color = block_color('L_SHAPE')
        self.rotate = block_cord('L_SHAPE')
    def flat_shape(self):
        self.pos = [(3,-1),(4,-1),(5,-1),(6,-1)]
        self.color = block_color('FLAT_SHAPE')
        self.rotate = block_cord('FLAT_SHAPE')
    def block_shape(self):
        self.pos = [(4,-1), (5,-1), (4,0), (5,0)]
        self.color = block_color('BLOCK_SHAPE')
        self.rotate = block_cord('BLOCK_SHAPE')
    def l_shape2(self):
        self.pos = [(5, -1), (3, 0), (4, 0), (5, 0)]
        self.color = block_color('L_SHAPE2')
        self.rotate = block_cord('L_SHAPE2')
    def z_shape(self):
        self.pos = [(3,0),(4,0), (4,-1),(5,-1) ]
        self.color = block_color('Z_SHAPE')
        self.rotate = block_cord('Z_SHAPE')
    def z_shape2(self):
        self.pos = [(3,-1),(4,-1),(4,0),(5,0) ]
        self.color = block_color('Z_SHAPE2')
        self.rotate = block_cord('Z_SHAPE2')
    def mount(self):
        self.pos = [(4,0),(5,0),(6,0),(5,-1)]
        self.color = block_color('MOUNT')
        self.rotate = block_cord('MOUNT')
    def t_shape(self):
        self.pos = [(4,1),(5,1),(6,1),(5,0),(5,-1)]
        self.color = block_color('T_SHAPE')
        self.rotate = block_cord('T_SHAPE')
    def plus_shape(self):
        self.pos = [(5,-1),(5,0),(5,1), (4,0), (6,0)]
        self.color = block_color('PLUS_SHAPE')
        self.rotate = block_cord('PLUS_SHAPE')
    def draw(self, grid):
        for x, y in self.pos:
            pygame.draw.rect(win, self.color, (x * cell_size, y *cell_size , cell_size - 1, cell_size - 1))
    def block_rotate(self,grid):
        self.rotated_state +=1
        if self.rotated_state == len(self.rotate):
            self.rotated_state = 0
        new_positions = [(x + self.x_offset, y + self.y_offset) for x, y in self.rotate[self.rotated_state]]

        for x, y in new_positions:
            if not (0 <= x < grid.cols and y < grid.rows):
                return  # out of bounds
            if y >= 0 and grid.cells[y][x] is not None and (x, y) not in self.pos:
                return  # collision

        # Passed all checks; now apply rotation
        old_pos = self.pos
        self.pos = new_positions
        for x, y in old_pos:
            if y >= 0:
                grid.cells[y][x] = None
        for x, y in self.pos:
            if y >= 0 and grid.cells[y][x] is None:
                grid.cells[y][x] = 'FULL'
    def move(self, grid):
        global game_state

        # Temporarily clear current block positions
        for x, y in self.pos:
            if y > -1:
                grid.cells[y][x] = None

        # Check if block can move down
        can_move = True
        for x, y in self.pos:
            new_y = y + 1
            if new_y >= grid.rows or (new_y > -1 and grid.cells[new_y][x] == 'FULL'):
                can_move = False
                break

        if can_move:
            self.y_offset += 1
            self.pos = [(x, y + 1) for x, y in self.pos]
            for x, y in self.pos:
                if y > -1 and grid.cells[y][x] is None:
                    grid.cells[y][x] = 'FULL'
            game_state = 'BLOCK_FALLING'
        else:
            for x, y in self.pos:
                if y > -1 and grid.cells[y][x] is None:
                    grid.cells[y][x] = 'FULL'
            game_state = 'BLOCK_NOT_FALLING'

    def player_move(self, grid, move):
        # Calculate new positions first
        new_positions = [(x + move, y) for x, y in self.pos]
        # Check for collisions or out-of-bounds in new positions
        for x, y in new_positions:
            if not (0 <= x < grid.cols):
                return
            if y > -1 and grid.cells[y][x] == 'FULL' and (x, y) not in self.pos:
                return

        # If all checks pass, perform the move
        old_pos = self.pos
        self.pos = new_positions
        self.x_offset += move

        # Clear old positions from the grid
        for x, y in old_pos:
            if y > -1:
                if grid.cells[y][x] == 'CLEAR_POWERUP':
                    grid.cells[y][x] = 'CLEAR_POWERUP'
                else:
                    grid.cells[y][x] = None

        # Apply new positions to the grid
        for x, y in self.pos:
            if y > -1:
                if grid.cells[y][x] == 'CLEAR_POWERUP':
                    grid.cells[y][x] = 'CLEAR_POWERUP'
                else:
                    grid.cells[y][x] = 'FULL'
    def clear_row(self,cells):
        for cell in cells:
            if cell in self.pos:
                self.pos.remove(cell)
    def lose(self):
        global game_over
        for _,y in self.pos:
            if y< 0:
                game_over = True

    def clear_board(self):
        self.pos = []
        self.x_offset = 0
        self.y_offset = 0
        self.rotated_state = 0
        self.rotate = [[]]
        self.color = None

    def check_powerup(self, grid):
        global time_interval
        for x, y in self.pos:
            if grid.cells[y][x] == 'CLEAR_POWERUP':
                # Clear all blocks except current one
                for block in blocks:
                    if block != blocks[-1]:
                        block.clear_board()

                grid.cells[y][x] = None  # Clear the power-up from the grid

                # Restart the timer to spawn a new one
                pygame.time.set_timer(clear_board, random.randint(10000,20000),1)  # e.g., spawn every 15s
                return True
            elif grid.cells[y][x] == 'SLOW_POWERUP':
                pygame.time.set_timer(slow_down, random.randint(20000, 30000),1 )
                time_interval = int(time_interval * 1.4)
                grid.cells[y][x] = None
        return False

class Next_block_display:
    def __init__(self, padding):
        self.padding = padding
        self.cell_size = (side_width - padding) // 4
        self.text  = font.render("Next Block: ", True, (0, 0, 0))
    def draw(self, choice):
        for i in range(4):
            for j in range(4):
                pygame.draw.rect(win,(0, 0, 0), ((j* self.cell_size) + (WIDTH + (self.padding//2) - side_width), i* self.cell_size + (HEIGHT//3.5), self.cell_size, self.cell_size ) )
                pygame.draw.rect(win, (55, 55, 55), ((j* self.cell_size) + (WIDTH + (self.padding//2) - side_width), i * self.cell_size + (HEIGHT//3.5), self.cell_size-1, self.cell_size-1))
        cords = block_cord(block_list[choice])[0]
        for x,y in cords:
            pygame.draw.rect(win, block_color(block_list[choice]), (((x-3) * self.cell_size) + (WIDTH + (self.padding // 2) - side_width),
                                                 ( y+1)* self.cell_size + (HEIGHT // 3.5), self.cell_size - 1,
                                                 self.cell_size - 1))
        text_rect = self.text.get_rect(center=((WIDTH - side_width + self.padding + self.cell_size *1.5, (HEIGHT//3.5) - self.cell_size//2)))
        win.blit(self.text, text_rect )


def block_cord(name):
    cords = {
        'L_SHAPE': [
            [(3, -1), (3, 0), (4, 0), (5, 0)],
            [(3, -1), (3, 0), (3, 1), (4, -1)],
            [(3, -1), (4, -1), (5, -1), (5, 0)],
            [(4, -1), (4, 0), (4, 1), (3, 1)]
        ],
        'FLAT_SHAPE': [
            [(3, -1), (4, -1), (5, -1), (6, -1)],
            [(5, -3), (5, -2), (5, -1), (5, 0)]
        ],
        'BLOCK_SHAPE': [
            [(4, -1), (5, -1), (4, 0), (5, 0)]
        ],
        'L_SHAPE2': [
            [(5, -1), (3, 0), (4, 0), (5, 0)],
            [(4, -1), (4, 0), (4, 1), (5, 1)],
            [(3, 1), (3, 0), (4, 0), (5, 0)],
            [(3, -1), (4, -1), (4, 0), (4, 1)]
        ],
        'Z_SHAPE': [
            [(3, 0), (4, 0), (4, -1), (5, -1)],
            [(3, -1), (3, 0), (4, 0), (4, 1)]
        ],
        'Z_SHAPE2': [
            [(3, -1), (4, -1), (4, 0), (5, 0)],
            [(3, 1), (3, 0), (4, 0), (4, -1)]
        ],
        'MOUNT': [
            [(4, 0), (5, 0), (6, 0), (5, -1)],
            [(5, -1), (5, 0), (5, 1), (6, 0)],
            [(4, 0), (5, 0), (5, 1), (6, 0)],
            [(4, 0), (5, 0), (5, -1), (5, 1)]
        ],
        'T_SHAPE': [
            [(4, 1), (5, 1), (6, 1), (5, 0), (5, -1)],
            [(4, -1), (4,0), (4,1),(5,0),(6,0)],
            [(4,-1), (5,-1),(6,-1),(5,0),(5,1)],
            [(4,0), (5,0),(6,0),(6,1),(6,-1)]
        ],
        'PLUS_SHAPE': [
            [(5,-1),(5,0),(5,1), (4,0), (6,0)]
        ]
    }
    return cords[name]

def block_color(name):
    colors = {
        'L_SHAPE': (0,89,255),
        'FLAT_SHAPE': (0,234,255),
        'BLOCK_SHAPE': (238,255,0),
        'L_SHAPE2': (255,145,0),
        'Z_SHAPE': (8,255,0),
        'Z_SHAPE2': (255,0,0),
        'MOUNT': (179,0,255),
        'T_SHAPE': (255,200,0),
        'PLUS_SHAPE': (248, 173, 255)
    }
    return colors.get(name)

def create_block(num):
    choice = block_list[num]
    blocks.append(Blocks())
    blocks[-1].l_shape()
    if choice == 'L_SHAPE':
        blocks[-1].l_shape()
    elif choice == 'FLAT_SHAPE':
        blocks[-1].flat_shape()
    elif choice == 'BLOCK_SHAPE':
        blocks[-1].block_shape()
    elif choice == 'L_SHAPE2' :
        blocks[-1].l_shape2()
    elif choice == 'Z_SHAPE':
        blocks[-1].z_shape()
    elif choice == 'Z_SHAPE2' :
        blocks[-1].z_shape2()
    elif choice == 'MOUNT':
        blocks[-1].mount()
    elif choice == 'T_SHAPE':
        blocks[-1].t_shape()
    elif choice == 'PLUS_SHAPE':
        blocks[-1].plus_shape()

def row_check(grid):
    full_rows = []

    # Step 1: Identify all full rows
    for row in reversed(range(grid.rows)):
        if all(grid.cells[row][col] == 'FULL' for col in range(grid.cols)):
            full_rows.append(row)

    if not full_rows:
        return False

    # Step 2: Clear full rows and move everything above down
    for row in full_rows:
        # Clear row
        for col in range(grid.cols):
            grid.cells[row][col] = None

        # Move all rows above down
        for y in range(row - 1, -1, -1):
            for x in range(grid.cols):
                if grid.cells[y][x] == 'FULL':
                    grid.cells[y + 1][x] = grid.cells[y][x]
                    grid.cells[y][x] = None

        # Update block positions
        for block in blocks:
            new_pos = []
            for x, y in block.pos:
                if y < row:
                    new_pos.append((x, y + 1))
                elif y > row:
                    new_pos.append((x, y))
                # Ignore blocks that were in the cleared row
            block.pos = new_pos
    return True
def gradientRect( window, left_colour, right_colour, target_rect ):
    """ Draw a horizontal-gradient filled rectangle covering <target_rect> """
    colour_rect = pygame.Surface( ( 2, 2 ) )                                   # tiny! 2x2 bitmap
    pygame.draw.line( colour_rect, left_colour,  ( 0,0 ), ( 0,1 ) )            # left colour line
    pygame.draw.line( colour_rect, right_colour, ( 1,0 ), ( 1,1 ) )            # right colour line
    colour_rect = pygame.transform.smoothscale( colour_rect, ( target_rect.width, target_rect.height ) )  # stretch!
    win.blit( colour_rect, target_rect )                                    # paint it

def ghost_block(block,grid):
    drop_distance = grid.rows
    for x, y in block.pos:
        for offset in range(1, grid.rows - y):
            if grid.cells[y + offset][x] == 'FULL' and (x, y + offset) not in block.pos:
                if offset < drop_distance:
                    drop_distance = offset
                break
        else:
            # No obstacle below this square
            if grid.rows - y < drop_distance:
                drop_distance = grid.rows - y

    drop_distance -= 1  # To sit just above the collision

    # Draw ghost block shifted down by drop_distance
    for x, y in block.pos:
        glow(pygame.Rect((x * cell_size, (y + drop_distance) * cell_size, cell_size, cell_size)), (255, 255, 255, 50))
def glow(rect, glow_color):
    for i in range(1, 3):
        glow_rect = rect.inflate(i * 4, i * 4)
        glow_surf = pygame.Surface(glow_rect.size, pygame.SRCALPHA)
        pygame.draw.rect(glow_surf, (*glow_color[:3], glow_color[3] // i), glow_surf.get_rect(), 2)
        win.blit(glow_surf, glow_rect.topleft)
    pygame.draw.rect(win, (255,255,255), rect, 2)
def readingFile():
    global leaderboard
    leaderboard.clear()
    try:
        with open("tetrisLeaderBoard.txt", "r") as file:
            for line in file:
                if line.strip() != '':
                    result = line.split(":")
                    leaderboard[result[0]] = result[1]
    except FileNotFoundError:
        open("tetrisLeaderBoard.txt", "w").close()
def writingtoFile(username, score):
    global leaderboard
    leaderboard[username] = score
    file = open("tetrisLeaderBoard.txt", "w")
    leaderboard = dict(sorted(leaderboard.items()))
    for entry,value in leaderboard.items():
        if entry.strip() != '' and value != '':
            file.write(f"{entry}: {value}")
            file.write("\n")
    file.close()

def main():
    global game_state
    global time_interval
    clock = pygame.time.Clock()
    grid = Grid(WIDTH, HEIGHT, cell_size)
    running = True
    create_block(random.randint(0, len(block_list) - 1))
    soft_drop_cooldown = 100
    last_drop_time = 0
    score = 0
    switch = True
    small_display = Next_block_display(10)
    pygame.time.set_timer(gravity, time_interval)
    pygame.time.set_timer(clear_board, random.randint(10000,20000),1)
    pygame.time.set_timer(slow_down,random.randint(20000,30000),1 )
    pygame.time.set_timer(time_increase, 5000)
    user_text = ""
    next_letter_upper = False
    while running:
        keys = pygame.key.get_pressed()
        clock.tick(FPS)
        current_time = pygame.time.get_ticks()
        score_text = font.render("SCORE: " + str(score), True, (0, 0, 0))
        win.fill((163, 163, 163))
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == gravity and game_over is False:
                for block in blocks:
                    block.move(grid)
            if event.type == pygame.KEYDOWN and game_over is False:
                if event.key == pygame.K_w and game_state == 'BLOCK_FALLING':
                    blocks[-1].block_rotate(grid)
            if event.type == time_increase:
                time_interval = max(50, time_interval - 25)
                pygame.time.set_timer(gravity, time_interval)
            if event.type == clear_board:
                grid.clear_powerup()
            if event.type == slow_down:
                grid.slow_powerup()
            if event.type == pygame.KEYDOWN and game_over is True:
                if event.key == pygame.K_BACKSPACE:
                    user_text = user_text[:-1]
                elif event.key == pygame.K_LSHIFT:
                    next_letter_upper = True
                elif event.key == pygame.K_RETURN:
                    readingFile()
                    writingtoFile(user_text, score)
                    for entry, value in leaderboard.items():
                        if entry.strip() != '' and value != '':
                            print(str(entry) + ": " + str(value))
                elif event.key == pygame.K_SPACE:
                    user_text+= " "
                else:
                    if next_letter_upper:
                        user_text += f"{pygame.key.name(event.key)}"
                        user_text = user_text[:-1] + user_text[-1].upper()
                        next_letter_upper = False
                    else:
                        user_text += f"{pygame.key.name(event.key)}"

        if game_over is False:
            if keys[pygame.K_s ] and game_state == 'BLOCK_FALLING':
                if current_time - last_drop_time > soft_drop_cooldown:
                    blocks[-1].move(grid)
                    last_drop_time = current_time
            elif keys[pygame.K_a] and game_state == 'BLOCK_FALLING':
                if current_time - last_drop_time > soft_drop_cooldown :
                    blocks[-1].player_move(grid, -1)
                    last_drop_time = current_time
            elif keys[pygame.K_d] and game_state == 'BLOCK_FALLING':
                if current_time - last_drop_time > soft_drop_cooldown :
                    blocks[-1].player_move(grid, 1)
                    last_drop_time = current_time
        if game_state == 'BLOCK_NOT_FALLING':
            blocks[-1].lose()
            create_block(block_choice)
            break_loop = False
            while row_check(grid):
                score +=100
            game_state = 'BLOCK_FALLING'
            switch = True
        elif switch is True:
            block_choice = random.randint(0, len(block_list) - 1)
            switch = False
        grid.draw(win)
        for block in blocks:
            block.draw(grid)
        if blocks[-1].check_powerup(grid):
            grid.clear()
        ghost_block(blocks[-1], grid)
        small_display.draw(block_choice)
        win.blit(score_text, ((WIDTH - side_width) + 5, HEIGHT//10))
        if game_over is True:
            pygame.time.set_timer(gravity, 0)
            pygame.time.set_timer(clear_board, 0)
            pygame.time.set_timer(slow_down, 0)
            pygame.time.set_timer(time_increase, 0)
            enter_user = font.render("ENTER USERNAME", True, (0,0,0), (255,255,255))
            text_rect = enter_user.get_rect(center=(WIDTH / 2, HEIGHT / 3))
            win.blit(enter_user , text_rect)
            user_input = font.render(user_text, True, (0, 0, 0), (255, 255, 255))
            user_rect = user_input.get_rect(center=(WIDTH / 2, HEIGHT / 2.5))
            win.blit(user_input, user_rect)
        pygame.display.update()
if __name__ == "__main__":
    main()