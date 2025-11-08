"""
Menu scene implementation.
"""

import esper
import pygame
import sys
from .base import BaseScene
from ..components import Position, Sprite, Text, MenuItem, Selected
from ..processors import RenderingProcessor, MenuInputProcessor
from ..resources import Resources
from .. import constants as c


class MenuScene(BaseScene):
    """
    Main menu scene displaying game title, dino sprite, and menu options.
    """

    def __init__(self, screen: pygame.Surface, clock: pygame.time.Clock):
        """
        Initialize menu scene.

        :param screen: Pygame display surface.
        :param clock: Pygame clock for frame rate control.
        """
        super().__init__(screen, clock)
        self.world_name = "menu"

    def setup(self) -> None:
        """
        Setup menu scene: switch to menu world, create entities, register processors.
        """
        # Switch to menu world context
        esper.switch_world(self.world_name)

        # Preload sprites
        Resources.load_all_sprites()

        # Create dino sprite entity
        dino_entity = esper.create_entity()
        esper.add_component(dino_entity, Position(c.DINO_X, c.DINO_Y))
        esper.add_component(dino_entity, Sprite(Resources.get_dino_sprite()))

        # Create menu items
        self._create_menu_items()

        # Register processors
        esper.add_processor(MenuInputProcessor(), priority=2)
        esper.add_processor(RenderingProcessor(self.screen), priority=1)

    def _create_menu_items(self) -> None:
        """
        Create menu item entities.
        """
        menu_items_config = [
            (c.MENU_START_TEXT, self._start_game),
            (c.MENU_QUIT_TEXT, self._quit_game),
        ]

        for i, (text, action) in enumerate(menu_items_config):
            entity = esper.create_entity()
            y_pos = c.MENU_Y_START + (i * c.MENU_ITEM_SPACING)

            esper.add_component(entity, Position(200, y_pos))
            esper.add_component(entity, Text(text, c.MENU_FONT_SIZE, c.COLOR_WHITE))
            esper.add_component(entity, MenuItem(text, action))

            # First item is selected by default
            if i == 0:
                esper.add_component(entity, Selected())

    def cleanup(self) -> None:
        """
        Cleanup menu scene resources.
        """
        # World cleanup will be handled by esper automatically
        pass

    def handle_events(self) -> None:
        """
        Handle pygame events.
        """
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False

    def update(self) -> None:
        """
        Update menu scene - process all registered processors.
        """
        esper.process()

    def _get_fps(self) -> int:
        """
        Get target FPS for menu scene.

        :return: Target frames per second.
        """
        return c.FPS

    def _start_game(self) -> None:
        """
        Action for START GAME menu item.
        Currently just prints a message (placeholder for future gameplay scene).
        """
        print("START GAME selected - gameplay will be implemented in future steps")
        # In future steps, this will transition to gameplay scene
        # For now, do nothing

    def _quit_game(self) -> None:
        """
        Action for QUIT menu item.
        Exits the game.
        """
        self.running = False
