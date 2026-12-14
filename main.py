import pygame
from tetrimino import Tetrimino
import random

# Main variables
WIDTH = 1280
HEIGHT = 720
FPS = 60

COLS = 10
ROWS = 20
CELL_SIZE = 30

BOARD_X = (WIDTH - COLS * CELL_SIZE) // 2
BOARD_Y = (HEIGHT - ROWS * CELL_SIZE) // 2

# Pamat
board = [[0 for col in range(COLS)] for row in range(ROWS)]

# setup
pygame.init()
pygame.key.set_repeat(200, 80)
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("TETRIMINOS")
clock = pygame.time.Clock()
running = True

# Grid
def draw_grid():
    for row in range(ROWS):
        for col in range(COLS):

            x = BOARD_X + col * CELL_SIZE
            y = BOARD_Y + row * CELL_SIZE

            if board[row][col] == 1:
                pygame.draw.rect(screen, "cyan",
                                 (x, y, CELL_SIZE, CELL_SIZE))

            pygame.draw.rect(screen, (50, 50, 50),
                             (x, y, CELL_SIZE, CELL_SIZE), 1)

# One piece
random_tetrimino = random.randint(0, 7)
print(random_tetrimino)
piece = Tetrimino(random_tetrimino)

piece_x = 3
piece_y = 0

def draw_piece():
    for x in range(piece.vyska):
        for y in range(piece.sirka):
            vykresli_index = piece.otoc(x, y, piece.smer)

            if piece.pole[vykresli_index] == 1:

                vykresli_x = BOARD_X + (piece_x + x) * CELL_SIZE
                vykresli_y = BOARD_Y + (piece_y + y) * CELL_SIZE

                rect = pygame.Rect(vykresli_x, vykresli_y, CELL_SIZE, CELL_SIZE)

                # We need Borders
                # Fill color
                pygame.draw.rect(screen, piece.farba, rect)
                # Border color
                pygame.draw.rect(screen, "black", rect, 2)

# Game loop
while running:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_LEFT:
                piece_x -= 1

            if event.key == pygame.K_RIGHT:
                piece_x += 1

            if event.key == pygame.K_DOWN:
                piece_y += 1

            if event.key == pygame.K_UP:
                piece.smer += 1
    screen.fill("darkblue")


    pygame.draw.rect(screen, "black", (
        BOARD_X,
        BOARD_Y,
        COLS * CELL_SIZE,
        ROWS * CELL_SIZE
    ))
 
    draw_grid()
    draw_piece()


    # Update
    pygame.display.flip()
    clock.tick(FPS)

pygame.quit()