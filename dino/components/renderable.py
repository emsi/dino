"""
Renderable components for visual representation.
"""

from dataclasses import dataclass
import pygame


@dataclass
class Sprite:
    """
    Component for rendering sprite images.

    :param surface: Pygame surface containing the sprite image.
    """
    surface: pygame.Surface


@dataclass
class Text:
    """
    Component for rendering text.

    :param content: Text string to display.
    :param font_size: Font size for the text.
    :param color: RGB color tuple for the text.
    """
    content: str
    font_size: int = 24
    color: tuple[int, int, int] = (255, 255, 255)
