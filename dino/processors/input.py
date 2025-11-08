"""
Input processing for menu navigation.
"""

import esper
import pygame
from ..components import MenuItem, Selected


class MenuInputProcessor(esper.Processor):
    """
    Processor for handling menu input (navigation and selection).
    """

    def __init__(self):
        """
        Initialize the menu input processor.
        """
        self.key_cooldown = 0
        self.cooldown_duration = 10  # frames

    def process(self) -> None:
        """
        Process keyboard input for menu navigation.
        Handles UP/DOWN arrow keys and RETURN for selection.
        """
        # Decrease cooldown counter
        if self.key_cooldown > 0:
            self.key_cooldown -= 1

        # Get all menu items
        menu_items = [(ent, item) for ent, item in esper.get_component(MenuItem)]

        if not menu_items:
            return

        # Get keyboard state
        keys = pygame.key.get_pressed()

        # Handle navigation only if cooldown has expired
        if self.key_cooldown == 0:
            if keys[pygame.K_UP]:
                self._move_selection(-1, menu_items)
                self.key_cooldown = self.cooldown_duration
            elif keys[pygame.K_DOWN]:
                self._move_selection(1, menu_items)
                self.key_cooldown = self.cooldown_duration
            elif keys[pygame.K_RETURN]:
                self._activate_selected(menu_items)
                self.key_cooldown = self.cooldown_duration

    def _move_selection(self, direction: int, menu_items: list[tuple[int, MenuItem]]) -> None:
        """
        Move selection up or down in the menu.

        :param direction: -1 for up, 1 for down.
        :param menu_items: List of (entity_id, MenuItem) tuples.
        """
        # Find currently selected item
        current_index = -1
        for i, (ent, _) in enumerate(menu_items):
            if esper.has_component(ent, Selected):
                current_index = i
                esper.remove_component(ent, Selected)
                break

        # Calculate new index with wrapping
        new_index = (current_index + direction) % len(menu_items)

        # Add Selected component to new item
        new_ent, _ = menu_items[new_index]
        esper.add_component(new_ent, Selected())

    def _activate_selected(self, menu_items: list[tuple[int, MenuItem]]) -> None:
        """
        Activate the action of the currently selected menu item.

        :param menu_items: List of (entity_id, MenuItem) tuples.
        """
        for ent, item in menu_items:
            if esper.has_component(ent, Selected):
                item.action()
                break
