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

# Pamäť (0 = prázdne, inak bude uložená farba ako string, napr. "cyan")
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

                # Kontrola kolízie s už uloženými kúskami
                if board[ny][nx] != 0:
                    return False

    return True


def lock_piece():
    """Uloží aktuálny kúsok a jeho farbu do boardu."""
    for x in range(piece.sirka):
        for y in range(piece.vyska):
            index = piece.otoc(x, y, piece.smer)
            if piece.pole[index] == 1:
                nx = piece_x + x
                ny = piece_y + y
                if 0 <= ny < ROWS and 0 <= nx < COLS:
                    board[ny][nx] = piece.farba


def spawn_piece():
    """Vytvorí nový náhodný kúsok na vrchu plochy."""
    return Tetrimino(random.randint(0, 6)), 3, 0


def draw_ui():
    title = title_font.render("TETRIMINOS", True, "white")
    screen.blit(title, (UI_X, UI_Y))

    panel = pygame.Rect(UI_X, UI_Y + 100, 400, 150)
    pygame.draw.rect(screen, (20, 20, 50), panel, border_radius=10)
    pygame.draw.rect(screen, "white", panel, 2, border_radius=10)

    label = score_font.render("SCORE", True, "white")
    value = score_font.render(str(score), True, "cyan")

    screen.blit(label, (UI_X + 20, UI_Y + 120))
    screen.blit(value, (UI_X + 20, UI_Y + 175))


def draw_grid():
    for row in range(ROWS):
        for col in range(COLS):
            x = BOARD_X + col * CELL_SIZE
            y = BOARD_Y + row * CELL_SIZE

            # Ak políčko nie je 0, je v ňom uložená farba
            if board[row][col] != 0:
                rect = pygame.Rect(x, y, CELL_SIZE, CELL_SIZE)
                pygame.draw.rect(screen, board[row][col], rect)
                pygame.draw.rect(screen, "black", rect, 2)

            # Jemná mriežka
            pygame.draw.rect(screen, (50, 50, 50),
                             (x, y, CELL_SIZE, CELL_SIZE), 1)


def draw_piece():
    for x in range(piece.vyska):
        for y in range(piece.sirka):
            vykresli_index = piece.otoc(x, y, piece.smer)

            if piece.pole[vykresli_index] == 1:
                vykresli_x = BOARD_X + (piece_x + x) * CELL_SIZE
                vykresli_y = BOARD_Y + (piece_y + y) * CELL_SIZE

                rect = pygame.Rect(vykresli_x, vykresli_y, CELL_SIZE, CELL_SIZE)
                pygame.draw.rect(screen, piece.farba, rect)
                pygame.draw.rect(screen, "black", rect, 2)


# Prvý kúsok
piece, piece_x, piece_y = spawn_piece()

# ---------------------------------------- GAME LOOP -------------------------------------------
while running:
    # Pripočítame čas od posledného snímku (v milisekundách)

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
                else:
                    # Ak stlačíš dole a narazíš, kúsok sa hneď uzamkne
                    lock_piece()
                    piece, piece_x, piece_y = spawn_piece()
                    if not valid_position(piece_x, piece_y, piece.smer):
                        running = False  # Game Over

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

    pygame.display.flip()

pygame.quit()
