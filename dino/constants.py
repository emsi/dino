"""
Game constants for the Dino game.
Following CLAUDE.md conventions: no magic numbers or strings.
"""

from typing import Final

# Screen dimensions
SCREEN_WIDTH: Final[int] = 600
SCREEN_HEIGHT: Final[int] = 200
SCREEN_SIZE: Final[tuple[int, int]] = (SCREEN_WIDTH, SCREEN_HEIGHT)

# Colors (RGB tuples)
COLOR_FOREST_GREEN: Final[tuple[int, int, int]] = (34, 139, 34)
COLOR_BLACK: Final[tuple[int, int, int]] = (0, 0, 0)
COLOR_WHITE: Final[tuple[int, int, int]] = (255, 255, 255)
COLOR_YELLOW: Final[tuple[int, int, int]] = (255, 255, 0)
COLOR_DARK_GREEN: Final[tuple[int, int, int]] = (0, 100, 0)
COLOR_LIGHT_GRAY: Final[tuple[int, int, int]] = (200, 200, 200)
COLOR_SELECTION_BG: Final[tuple[int, int, int]] = (255, 255, 255)
COLOR_SELECTION_TEXT: Final[tuple[int, int, int]] = (0, 0, 0)

# Frame rate
FPS: Final[int] = 60

# Menu settings
MENU_TITLE: Final[str] = "DINO GAME"
MENU_START_TEXT: Final[str] = "START GAME"
MENU_QUIT_TEXT: Final[str] = "QUIT"
MENU_FONT_SIZE: Final[int] = 28
MENU_TITLE_FONT_SIZE: Final[int] = 40
MENU_ITEM_SPACING: Final[int] = 50
MENU_Y_START: Final[int] = 110
MENU_TITLE_Y: Final[int] = 30
MENU_X_CENTER: Final[int] = SCREEN_WIDTH // 2
MENU_SELECTION_PADDING: Final[int] = 10
MENU_SELECTION_BORDER_WIDTH: Final[int] = 3
MENU_TITLE_SHADOW_OFFSET: Final[int] = 2

# Dino settings
DINO_X: Final[int] = 50
DINO_Y: Final[int] = 100
DINO_WIDTH: Final[int] = 45
DINO_HEIGHT: Final[int] = 50

# Asset paths
ASSET_PATH_DINO: Final[str] = "assets/dino.png"
ASSET_PATH_FLOOR: Final[str] = "assets/floor.png"
ASSET_PATH_CACTUS: Final[str] = "assets/cac.png"
ASSET_PATH_BULLET: Final[str] = "assets/bullet.jfif"

# Floor settings
FLOOR_WIDTH: Final[int] = 1200
FLOOR_HEIGHT: Final[int] = 13
FLOOR_Y: Final[int] = 147
