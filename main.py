
from pathlib import Path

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


if __name__ == "__main__":
    main()
