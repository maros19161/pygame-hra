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

BOARD_X = 150
BOARD_Y = (HEIGHT - ROWS * CELL_SIZE) // 2

# Pamät
board = [[0 for col in range(COLS)] for row in range(ROWS)]

# setup
pygame.init()
pygame.key.set_repeat(200, 80)
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("TETRIMINOS")
clock = pygame.time.Clock()
running = True

# UI tweaks below
title_font = pygame.font.Font(None, 80)
score_font = pygame.font.Font(None, 40)

score = 0 # That's for later, I am too lazy now

# Right UI feature coordinates
UI_X = 800
UI_Y = 60



def valid_position(px, py, smer):
    for x in range(piece.sirka):
        for y in range(piece.vyska):

            index = piece.otoc(x, y, smer)

            if piece.pole[index] == 1:

                nx = px + x
                ny = py + y

                
                if nx < 0 or nx >= COLS:
                    return False

                if ny < 0 or ny >= ROWS:
                    return False

                # Matrix
                if board[ny][nx] != 0:
                    return False

    return True

def draw_ui():

    # Game title
    title = title_font.render("TETRIMINOS", True, "white")
    screen.blit(title, (UI_X, UI_Y))

    panel = pygame.Rect(UI_X, UI_Y + 100, 400, 150)

    pygame.draw.rect(screen, (20, 20, 50), panel, border_radius=10)
    pygame.draw.rect(screen, "white", panel, 2, border_radius=10)

    # Scoreboard text
    label = score_font.render("SCORE", True, "white")
    value = score_font.render(str(score), True, "cyan")

    screen.blit(label, (UI_X + 20, UI_Y + 120))
    screen.blit(value, (UI_X + 20, UI_Y + 175))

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

# ---------------------------------------- GAME LOOP -------------------------------------------
# Game loop
while running:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_LEFT:
                if valid_position(piece_x - 1, piece_y, piece.smer):
                    piece_x -= 1

            if event.key == pygame.K_RIGHT:
                if valid_position(piece_x + 1, piece_y, piece.smer):
                    piece_x += 1

            if event.key == pygame.K_DOWN:
                if valid_position(piece_x, piece_y + 1, piece.smer):
                    piece_y += 1

            if event.key == pygame.K_UP:
                if valid_position(piece_x, piece_y, piece.smer + 1):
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
    draw_ui() 


    # Update
    pygame.display.flip()
    clock.tick(FPS)

pygame.quit()