import pygame
import math
import random

pygame.init()

WIDTH, HEIGHT = 800, 600
cell_size = 100
FPS = 60
win = pygame.display.set_mode((WIDTH, HEIGHT), pygame.SCALED | pygame.DOUBLEBUF | pygame.HWSURFACE, vsync=1)
pygame.display.set_caption("Mine Sweeper")
font = pygame.font.Font('freesansbold.ttf', cell_size //2)

class Grid:
    def __init__(self, width, height, cell_size):
        self.rows = height // cell_size
        self.cols = width // cell_size
        self.cell_size = cell_size
        self.cells = [[None for _ in range(self.cols)] for _ in range(self.rows)]
        self.checked_squares = []
        self.flags = []
        self.reveal_mines = False

    def draw(self, window):
        for row in range(self.rows):
            for col in range(self.cols):
                pygame.draw.rect(window, (0, 0, 0),
                                 (col * self.cell_size, row * self.cell_size, self.cell_size, self.cell_size))
                pygame.draw.rect(window, (75, 75, 75),
                                 (col * self.cell_size, row * self.cell_size, self.cell_size - 1, self.cell_size - 1))

                if self.cells[row][col] == 'Empty':
                    pygame.draw.rect(window, (255, 255, 255),
                                     (col * self.cell_size, row * self.cell_size, self.cell_size - 1, self.cell_size - 1))
                    self.calc_num(row, col)

                elif self.reveal_mines and self.cells[row][col] == 'Mine':
                    pygame.draw.rect(window, (255, 0, 0),
                                     (col * self.cell_size, row * self.cell_size, self.cell_size - 1, self.cell_size - 1))

        for cel in self.flags:
            pygame.draw.rect(window, (255, 0, 255),
                             (cel[1] * self.cell_size + self.cell_size/4, cel[0] * self.cell_size +self.cell_size/4, self.cell_size /2, self.cell_size /2))

    def mine(self):
        ratio = (self.rows * self.cols)
        min_mine = random.randint(ratio // 10, ratio // 5)
        for _ in range(min_mine):
            rand_row = random.randrange(self.rows)
            rand_col = random.randrange(self.cols)
            while self.cells[rand_row][rand_col] is not None:
                rand_row = random.randrange(self.rows)
                rand_col = random.randrange(self.cols)
            self.cells[rand_row][rand_col] = 'Mine'

    def move(self, x, y):
        if (x, y) in self.flags:
            self.flags.remove((x, y))
        if self.cells[x][y] is None:
            self.cells[x][y] = 'Empty'
            return False
        elif self.cells[x][y] == 'Mine':
            return True

    def calc_num(self, row, col):
        for item in self.checked_squares:
            if item[0] == row and item[1] == col:
                text = font.render(str(item[2]), True, (0, 0, 255))
                win.blit(text, (col * self.cell_size + self.cell_size//2.7, row * self.cell_size + self.cell_size//3.8))
                return
        mines = 0
        for dx in [-1, 0, 1]:
            for dy in [-1, 0, 1]:
                if dx == 0 and dy == 0:
                    continue
                nx, ny = row + dx, col + dy
                if 0 <= nx < self.rows and 0 <= ny < self.cols:
                    if self.cells[nx][ny] == 'Mine':
                        mines += 1
        if mines > 0:
            self.checked_squares.append((row, col, mines))

    def flag(self, x, y):
        if self.cells[x][y] is None or self.cells[x][y] == 'Mine':
            self.flags.append((x, y))

    def win_check(self):
        for row in range(self.rows):
            for col in range(self.cols):
                if self.cells[row][col] == 'Mine':
                    if (row, col) not in self.flags:
                        return False
                if self.cells[row][col] == None:
                    if (row,col) in self.flags:
                        return False
        return True
    def first_move(self):
        rand_row = random.randrange(self.rows)
        rand_col = random.randrange(self.cols)
        while self.cells[rand_row][rand_col] != 'Mine':
            rand_row = random.randrange(self.rows)
            rand_col = random.randrange(self.cols)
        self.cells[rand_row][rand_col] = 'Empty'
def main():
    clock = pygame.time.Clock()
    grid = Grid(WIDTH, HEIGHT, cell_size)
    running = True
    grid.mine()
    middle_mouse_held = False
    grid.first_move()
    while running:
        clock.tick(FPS)
        mouse_pos = pygame.mouse.get_pos()
        mouse_x = mouse_pos[0] // cell_size
        mouse_y = mouse_pos[1] // cell_size

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            elif event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:
                    if grid.move(mouse_y, mouse_x):
                        running = False
                elif event.button == 3:
                    grid.flag(mouse_y, mouse_x)
                elif event.button == 2:
                    middle_mouse_held = True

            elif event.type == pygame.MOUSEBUTTONUP:
                if event.button == 2:
                    middle_mouse_held = False
        if grid.win_check():
            print("win")
        grid.reveal_mines = middle_mouse_held
        grid.draw(win)
        pygame.display.update()

if __name__ == "__main__":
    main()
