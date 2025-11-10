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
COLOR_GREEN: Final[tuple[int, int, int]] = (0, 255, 0)  # Original bright green for gameplay
COLOR_FOREST_GREEN: Final[tuple[int, int, int]] = (34, 139, 34)  # Forest green for menu
COLOR_BLACK: Final[tuple[int, int, int]] = (0, 0, 0)
COLOR_WHITE: Final[tuple[int, int, int]] = (255, 255, 255)
COLOR_YELLOW: Final[tuple[int, int, int]] = (255, 255, 0)
COLOR_DARK_GREEN: Final[tuple[int, int, int]] = (0, 100, 0)
COLOR_LIGHT_GRAY: Final[tuple[int, int, int]] = (200, 200, 200)
COLOR_SELECTION_BG: Final[tuple[int, int, int]] = (255, 255, 255)
COLOR_SELECTION_TEXT: Final[tuple[int, int, int]] = (0, 0, 0)
COLOR_RED: Final[tuple[int, int, int]] = (255, 0, 0)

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
ASSET_PATH_HEART: Final[str] = "assets/heart.svg"

# Floor settings
FLOOR_WIDTH: Final[int] = 1200
FLOOR_HEIGHT: Final[int] = 13
FLOOR_Y: Final[int] = 147

# Physics constants
GRAVITY: Final[float] = 0.6
JUMP_VELOCITY: Final[float] = -12.0
GROUND_Y: Final[int] = 97  # Y position where dino stands on floor

# Scrolling settings
SCROLL_SPEED: Final[float] = -5.0

# Cactus settings
CACTUS_WIDTH: Final[int] = 20
CACTUS_HEIGHT: Final[int] = 40
CACTUS_Y: Final[int] = 107  # Y position for cacti on floor
CACTUS_SPAWN_MIN: Final[int] = 60  # Minimum frames between spawns
CACTUS_SPAWN_MAX: Final[int] = 120  # Maximum frames between spawns
CACTUS_DESTROY_X: Final[int] = -50  # X position to destroy off-screen cacti

# Forgiving hitbox shrinking (per-side configuration)
# Dino: Shrink evenly on all sides for fair gameplay
DINO_HITBOX_SHRINK_LEFT: Final[int] = 5
DINO_HITBOX_SHRINK_RIGHT: Final[int] = 5
DINO_HITBOX_SHRINK_TOP: Final[int] = 5
DINO_HITBOX_SHRINK_BOTTOM: Final[int] = 5

# Cactus: Shrink left/right/top but not bottom (stands on ground)
CACTUS_HITBOX_SHRINK_LEFT: Final[int] = 3
CACTUS_HITBOX_SHRINK_RIGHT: Final[int] = 2
CACTUS_HITBOX_SHRINK_TOP: Final[int] = 3
CACTUS_HITBOX_SHRINK_BOTTOM: Final[int] = 0

# Game over settings
GAME_OVER_TEXT: Final[str] = "GAME OVER"
GAME_OVER_SUBTITLE: Final[str] = "Press any key to return to menu"
GAME_OVER_FONT_SIZE: Final[int] = 36
GAME_OVER_SUBTITLE_FONT_SIZE: Final[int] = 20
GAME_OVER_Y: Final[int] = 70
GAME_OVER_SUBTITLE_Y: Final[int] = 110

# Score and Lives UI settings
SCORE_FONT_SIZE: Final[int] = 24
SCORE_X: Final[int] = 10
SCORE_Y: Final[int] = 10
LIVES_FONT_SIZE: Final[int] = 24
LIVES_X: Final[int] = SCREEN_WIDTH - 10
LIVES_Y: Final[int] = 10
HEART_SYMBOL: Final[str] = "♥"
HEART_WIDTH: Final[int] = 20
HEART_HEIGHT: Final[int] = 20
HEART_SPACING: Final[int] = 25
SCORE_POINTS_PER_CACTUS: Final[int] = 10
DEFAULT_LIVES: Final[int] = 3
INVULNERABILITY_FRAMES: Final[int] = 60  # 1 second at 60 FPS
