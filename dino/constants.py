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
COLOR_GREEN: Final[tuple[int, int, int]] = (0, 255, 0)
COLOR_BLACK: Final[tuple[int, int, int]] = (0, 0, 0)
COLOR_WHITE: Final[tuple[int, int, int]] = (255, 255, 255)
COLOR_YELLOW: Final[tuple[int, int, int]] = (255, 255, 0)

# Frame rate
FPS: Final[int] = 60

# Menu settings
MENU_TITLE: Final[str] = "DINO GAME"
MENU_START_TEXT: Final[str] = "START GAME"
MENU_QUIT_TEXT: Final[str] = "QUIT"
MENU_FONT_SIZE: Final[int] = 24
MENU_TITLE_FONT_SIZE: Final[int] = 32
MENU_ITEM_SPACING: Final[int] = 40
MENU_Y_START: Final[int] = 120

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
