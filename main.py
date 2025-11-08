"""
Dino Game - Step 01: Menu Scene with ECS
Main entry point for the game.
"""

import pygame
import sys
from dino.scenes import MenuScene
from dino import constants as c


def main() -> None:
    """
    Initialize pygame and run the menu scene.
    """
    # Initialize pygame
    pygame.init()

    # Create display and clock
    screen = pygame.display.set_mode(c.SCREEN_SIZE)
    pygame.display.set_caption("Dino Game - Step 01")
    clock = pygame.time.Clock()

    # Create and run menu scene
    menu = MenuScene(screen, clock)
    menu.run()

    # Cleanup
    pygame.quit()
    sys.exit()


if __name__ == "__main__":
    main()
