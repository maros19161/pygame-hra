
from pathlib import Path
import random

import pygame


SCREEN_SIZE = (1280, 720)
FPS = 60

COLORS = {
    "background": (18, 18, 24),
    "panel": (30, 30, 40),
    "panel_highlight": (50, 50, 66),
    "text": (244, 244, 248),
    "muted_text": (160, 160, 175),
    "accent": (92, 220, 255),
    "grid": (55, 55, 62),
}


def load_asset(asset_path: Path) -> pygame.Surface:
    """Load an image relative to the project, keeping its transparency."""
    return pygame.image.load(asset_path).convert_alpha()


def scaled_asset(asset: pygame.Surface, size: tuple[int, int]) -> pygame.Surface:
    """Scale an asset with smooth edges for the game UI."""
    return pygame.transform.smoothscale(asset, size)


def draw_text(screen, font, message, position, color):
    screen.blit(font.render(message, True, color), position)


def draw_panel(screen, rectangle, title, value, title_font, value_font):
    pygame.draw.rect(screen, COLORS["panel"], rectangle, border_radius=12)
    pygame.draw.rect(screen, COLORS["panel_highlight"], rectangle, width=2, border_radius=12)
    draw_text(screen, title_font, title, (rectangle.x + 20, rectangle.y + 14), COLORS["muted_text"])
    draw_text(screen, value_font, value, (rectangle.x + 20, rectangle.y + 42), COLORS["text"])


def main():
    pygame.init()
    screen = pygame.display.set_mode(SCREEN_SIZE)
    pygame.display.set_caption("Tetris")
    clock = pygame.time.Clock()

    project_dir = Path(__file__).resolve().parent
    asset_dir = project_dir / "assety"
    title = load_asset(asset_dir / "Title" / "Title_No_BG.png")
    board = load_asset(asset_dir / "Board" / "Board.png")
    preview_shapes = [
        load_asset(asset_dir / "Shape Blocks" / "T.png"),
        load_asset(asset_dir / "Shape Blocks" / "I.png"),
        load_asset(asset_dir / "Shape Blocks" / "L.png"),
    ]

    title_font = pygame.font.Font(None, 28)
    value_font = pygame.font.Font(None, 38)
    controls_font = pygame.font.Font(None, 25)
    prompt_font = pygame.font.Font(None, 32)

    board_surface = scaled_asset(board, (300, 550))
    title_surface = scaled_asset(title, (460, 58))
    preview_surfaces = [scaled_asset(shape, (76, 76)) for shape in preview_shapes]

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        screen.fill(COLORS["background"])
        screen.blit(title_surface, (150, 28))
        screen.blit(board_surface, (230, 112))

        # A small demonstration stack keeps the empty board visually grounded.
        block_colors = [(92, 220, 255), (156, 91, 220), (255, 220, 82)]
        for index, color in enumerate(block_colors):
            x = 353 + index * 24
            y = 584 - (index % 2) * 24
            pygame.draw.rect(screen, color, (x, y, 22, 22), border_radius=3)

        panel_x = 760
        draw_panel(screen, pygame.Rect(panel_x, 120, 320, 96), "SCORE", "000000", title_font, value_font)
        draw_panel(screen, pygame.Rect(panel_x, 232, 320, 96), "LEVEL", "01", title_font, value_font)
        draw_panel(screen, pygame.Rect(panel_x, 344, 320, 174), "NEXT", "", title_font, value_font)
        for index, preview in enumerate(preview_surfaces):
            screen.blit(preview, (panel_x + 28 + index * 88, 405))

        controls_rect = pygame.Rect(panel_x, 538, 320, 112)
        pygame.draw.rect(screen, COLORS["panel"], controls_rect, border_radius=12)
        pygame.draw.rect(screen, COLORS["panel_highlight"], controls_rect, width=2, border_radius=12)
        draw_text(screen, title_font, "CONTROLS", (panel_x + 20, 552), COLORS["muted_text"])
        draw_text(screen, controls_font, "← →  move     ↑  rotate", (panel_x + 20, 582), COLORS["text"])
        draw_text(screen, controls_font, "↓  soft drop   SPACE  hard drop", (panel_x + 20, 612), COLORS["text"])

        prompt = "PRESS ENTER TO START"
        prompt_width = prompt_font.size(prompt)[0]
        draw_text(screen, prompt_font, prompt, ((SCREEN_SIZE[0] - prompt_width) // 2, 675), COLORS["accent"])

        pygame.display.flip()
        clock.tick(FPS)

    pygame.quit()


BOARD_W, BOARD_H = 10, 20
CELL = 25
BOARD_X, BOARD_Y = 255, 137
SHAPES = {
    "I": [[1, 1, 1, 1]], "J": [[1, 0, 0], [1, 1, 1]],
    "L": [[0, 0, 1], [1, 1, 1]], "O": [[1, 1], [1, 1]],
    "S": [[0, 1, 1], [1, 1, 0]], "T": [[0, 1, 0], [1, 1, 1]],
    "Z": [[1, 1, 0], [0, 1, 1]],
}
PIECE_COLORS = {
    "I": (92, 220, 255), "J": (70, 115, 225), "L": (240, 145, 45),
    "O": (245, 220, 65), "S": (75, 225, 95), "T": (165, 95, 220), "Z": (235, 75, 80),
}


def game_piece(name):
    shape = [row[:] for row in SHAPES[name]]
    return {"name": name, "shape": shape, "x": (BOARD_W - len(shape[0])) // 2, "y": 0}


def game_cells(piece):
    return [(piece["x"] + x, piece["y"] + y) for y, row in enumerate(piece["shape"])
            for x, filled in enumerate(row) if filled]


def game_valid(piece, board):
    return all(0 <= x < BOARD_W and 0 <= y < BOARD_H and board[y][x] is None
               for x, y in game_cells(piece))


def game_move(piece, board, dx, dy):
    piece["x"] += dx
    piece["y"] += dy
    if not game_valid(piece, board):
        piece["x"] -= dx
        piece["y"] -= dy
        return False
    return True


def game_rotate(piece, board):
    old_shape, old_x = piece["shape"], piece["x"]
    piece["shape"] = [list(row) for row in zip(*old_shape[::-1])]
    for offset in (0, -1, 1, -2, 2):
        piece["x"] = old_x + offset
        if game_valid(piece, board):
            return
    piece["shape"], piece["x"] = old_shape, old_x


def game_lock(piece, board):
    for x, y in game_cells(piece):
        if 0 <= y < BOARD_H:
            board[y][x] = piece["name"]


def game_clear_lines(board):
    remaining = [row for row in board if any(cell is None for cell in row)]
    cleared = BOARD_H - len(remaining)
    board[:] = [[None] * BOARD_W for _ in range(cleared)] + remaining
    return cleared


def game_block(screen, x, y, color, outline=False):
    rect = pygame.Rect(BOARD_X + x * CELL + 2, BOARD_Y + y * CELL + 2, CELL - 4, CELL - 4)
    pygame.draw.rect(screen, color, rect, width=2 if outline else 0, border_radius=4)
    if not outline:
        pygame.draw.line(screen, tuple(min(255, c + 35) for c in color), rect.topleft, rect.topright, 2)


def game_draw_board(screen, board, piece):
    pygame.draw.rect(screen, (35, 35, 40), (BOARD_X, BOARD_Y, BOARD_W * CELL, BOARD_H * CELL))
    for y in range(BOARD_H):
        for x in range(BOARD_W):
            pygame.draw.rect(screen, COLORS["grid"], (BOARD_X + x * CELL, BOARD_Y + y * CELL, CELL, CELL), 1)
            if board[y][x]:
                game_block(screen, x, y, PIECE_COLORS[board[y][x]])
    if piece:
        ghost = {**piece, "shape": [row[:] for row in piece["shape"]]}
        while game_move(ghost, board, 0, 1):
            pass
        for x, y in game_cells(ghost):
            game_block(screen, x, y, PIECE_COLORS[piece["name"]], True)
        for x, y in game_cells(piece):
            game_block(screen, x, y, PIECE_COLORS[piece["name"]])


def game_preview(screen, name, origin):
    shape, color, size = SHAPES[name], PIECE_COLORS[name], 18
    for y, row in enumerate(shape):
        for x, filled in enumerate(row):
            if filled:
                rect = pygame.Rect(origin[0] + x * size, origin[1] + y * size, size - 2, size - 2)
                pygame.draw.rect(screen, color, rect, border_radius=3)


def game_main():
    pygame.init()
    screen = pygame.display.set_mode(SCREEN_SIZE)
    pygame.display.set_caption("Tetris")
    clock = pygame.time.Clock()
    asset_dir = Path(__file__).resolve().parent / "assety"
    title = pygame.transform.smoothscale(load_asset(asset_dir / "Title" / "Title_No_BG.png"), (460, 58))
    frame = pygame.transform.smoothscale(load_asset(asset_dir / "Board" / "Board.png"), (300, 550))
    title_font, value_font = pygame.font.Font(None, 28), pygame.font.Font(None, 38)
    controls_font, prompt_font = pygame.font.Font(None, 24), pygame.font.Font(None, 32)
    names = list(SHAPES)
    rng = random.Random()
    board, current = [[None] * BOARD_W for _ in range(BOARD_H)], None
    next_name, score, lines, level, fall_timer, state = rng.choice(names), 0, 0, 1, 0, "ready"

    def start_game():
        nonlocal board, current, next_name, score, lines, level, fall_timer, state
        board = [[None] * BOARD_W for _ in range(BOARD_H)]
        current, next_name = game_piece(next_name), rng.choice(names)
        score, lines, level, fall_timer, state = 0, 0, 1, 0, "playing"

    running = True
    while running:
        dt = clock.tick(FPS)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN and state in ("ready", "game_over"):
                    start_game()
                elif state == "playing" and current:
                    if event.key == pygame.K_LEFT: game_move(current, board, -1, 0)
                    elif event.key == pygame.K_RIGHT: game_move(current, board, 1, 0)
                    elif event.key == pygame.K_UP: game_rotate(current, board)
                    elif event.key == pygame.K_DOWN and game_move(current, board, 0, 1): score += 1
                    elif event.key == pygame.K_SPACE:
                        distance = 0
                        while game_move(current, board, 0, 1): distance += 1
                        score += distance * 2

        if state == "playing" and current:
            fall_timer += dt
            if fall_timer >= max(90, 650 - (level - 1) * 55):
                fall_timer = 0
                if not game_move(current, board, 0, 1):
                    game_lock(current, board)
                    cleared = game_clear_lines(board)
                    score += (0, 100, 300, 500, 800)[cleared] * level
                    lines += cleared
                    level = lines // 10 + 1
                    current, next_name = game_piece(next_name), rng.choice(names)
                    if not game_valid(current, board): state = "game_over"

        screen.fill(COLORS["background"])
        screen.blit(title, (150, 28))
        screen.blit(frame, (230, 112))
        game_draw_board(screen, board, current if state == "playing" else None)
        panel_x = 760
        draw_panel(screen, pygame.Rect(panel_x, 120, 320, 96), "SCORE", f"{score:06d}", title_font, value_font)
        draw_panel(screen, pygame.Rect(panel_x, 232, 320, 96), "LEVEL", f"{level:02d}", title_font, value_font)
        draw_panel(screen, pygame.Rect(panel_x, 344, 320, 174), "NEXT", "", title_font, value_font)
        game_preview(screen, next_name, (panel_x + 35, 405))
        controls = pygame.Rect(panel_x, 538, 320, 112)
        pygame.draw.rect(screen, COLORS["panel"], controls, border_radius=12)
        pygame.draw.rect(screen, COLORS["panel_highlight"], controls, width=2, border_radius=12)
        draw_text(screen, title_font, "CONTROLS", (panel_x + 20, 552), COLORS["muted_text"])
        draw_text(screen, controls_font, "LEFT / RIGHT  move    UP  rotate", (panel_x + 20, 580), COLORS["text"])
        draw_text(screen, controls_font, "DOWN  drop     SPACE  hard drop", (panel_x + 20, 608), COLORS["text"])
        prompt = "PRESS ENTER TO START" if state == "ready" else "GAME OVER - PRESS ENTER" if state == "game_over" else f"LINES: {lines:03d}"
        draw_text(screen, prompt_font, prompt, ((SCREEN_SIZE[0] - prompt_font.size(prompt)[0]) // 2, 675), COLORS["accent"])
        pygame.display.flip()
    pygame.quit()


if __name__ == "__main__":
    game_main()
