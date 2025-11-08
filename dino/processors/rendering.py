"""
Rendering processor for drawing all visual elements.
"""

import esper
import pygame
from ..components import Position, Sprite, Text, Selected
from ..resources import Resources
from .. import constants as c


class RenderingProcessor(esper.Processor):
    """
    Processor responsible for rendering all visual elements to the screen.
    Handles background, sprites, and text rendering.
    """

    def __init__(self, screen: pygame.Surface):
        """
        Initialize the rendering processor.

        :param screen: Pygame surface to render to.
        """
        self.screen = screen

    def process(self) -> None:
        """
        Process rendering for all entities with visual components.
        Executed once per frame.
        """
        # Clear screen with green background
        self.screen.fill(c.COLOR_GREEN)

        # Render all sprites
        for ent, (pos, sprite) in esper.get_components(Position, Sprite):
            self.screen.blit(sprite.surface, (int(pos.x), int(pos.y)))

        # Render all text
        for ent, (pos, text) in esper.get_components(Position, Text):
            font = Resources.get_font(text.font_size)

            # Check if this menu item is selected
            is_selected = esper.has_component(ent, Selected)

            # Use different color for selected items
            color = c.COLOR_YELLOW if is_selected else text.color

            # Add selection indicator for selected items
            prefix = "> " if is_selected else "  "
            display_text = prefix + text.content

            text_surface = font.render(display_text, True, color)
            self.screen.blit(text_surface, (int(pos.x), int(pos.y)))

        # Update display
        pygame.display.update()
