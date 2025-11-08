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

        # Create title
        self._create_title()

        # Create menu items
        self._create_menu_items()

        # Register processors
        esper.add_processor(MenuInputProcessor(), priority=2)
        esper.add_processor(RenderingProcessor(self.screen), priority=1)

    def _create_title(self) -> None:
        """
        Create title entity centered at top of screen.
        """
        title_entity = esper.create_entity()

        # Calculate centered x position
        font = Resources.get_font(c.MENU_TITLE_FONT_SIZE)
        title_surface = font.render(c.MENU_TITLE, True, c.COLOR_WHITE)
        title_width = title_surface.get_width()
        x_pos = c.MENU_X_CENTER - (title_width // 2)

        esper.add_component(title_entity, Position(x_pos, c.MENU_TITLE_Y))
        esper.add_component(title_entity, Text(c.MENU_TITLE, c.MENU_TITLE_FONT_SIZE, c.COLOR_WHITE))

    def _create_menu_items(self) -> None:
        """
        Create menu item entities centered horizontally.
        """
        menu_items_config = [
            (c.MENU_START_TEXT, self._start_game),
            (c.MENU_QUIT_TEXT, self._quit_game),
        ]

        font = Resources.get_font(c.MENU_FONT_SIZE)

        for i, (text, action) in enumerate(menu_items_config):
            entity = esper.create_entity()
            y_pos = c.MENU_Y_START + (i * c.MENU_ITEM_SPACING)

            # Calculate centered x position (accounting for "> " prefix)
            display_text = "> " + text
            text_surface = font.render(display_text, True, c.COLOR_WHITE)
            text_width = text_surface.get_width()
            x_pos = c.MENU_X_CENTER - (text_width // 2)

            esper.add_component(entity, Position(x_pos, y_pos))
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
        Transitions to gameplay scene.
        """
        from .gameplay import GameplayScene

        # Create and run gameplay scene
        gameplay = GameplayScene(self.screen, self.clock, self._return_from_gameplay)
        gameplay.run()

        # When gameplay ends, return to menu by re-setting up
        self._return_from_gameplay()

    def _return_from_gameplay(self) -> None:
        """
        Return from gameplay to menu.
        Re-setup the menu scene.
        """
        # Switch back to menu world
        esper.switch_world(self.world_name)

    def _quit_game(self) -> None:
        """
        Action for QUIT menu item.
        Exits the game.
        """
        self.running = False
