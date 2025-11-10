"""
Resource management for loading and caching game assets.
"""

import pygame
from PIL import Image
from typing import Final
from . import constants as c


class Resources:
    """
    Singleton-style resource manager for game assets.
    Loads and caches sprites and fonts.
    """

    _sprites: dict[str, pygame.Surface] = {}
    _fonts: dict[int, pygame.font.Font] = {}

    @classmethod
    def load_sprite(cls, path: str, width: int, height: int) -> pygame.Surface:
        """
        Load a sprite from file and convert to pygame Surface.
        Uses PIL for loading, then converts to pygame format.
        Results are cached to avoid reloading.

        :param path: Path to the image file.
        :param width: Desired width after resizing.
        :param height: Desired height after resizing.
        :return: Pygame Surface containing the sprite.
        """
        cache_key = f"{path}_{width}_{height}"

        if cache_key not in cls._sprites:
            pil_image = Image.open(path).convert("RGBA").resize((width, height))
            mode = pil_image.mode
            size = pil_image.size
            data = pil_image.tobytes()
            surface = pygame.image.fromstring(data, size, mode)
            cls._sprites[cache_key] = surface

        return cls._sprites[cache_key]

    @classmethod
    def get_font(cls, size: int) -> pygame.font.Font:
        """
        Get a font of specified size. Fonts are cached.

        :param size: Font size in points.
        :return: Pygame Font object.
        """
        if size not in cls._fonts:
            cls._fonts[size] = pygame.font.Font(None, size)

        return cls._fonts[size]

    @classmethod
    def load_svg(cls, path: str, width: int, height: int) -> pygame.Surface:
        """
        Load an SVG file and convert to pygame Surface.
        Uses pygame's native SVG support, then scales to desired size.
        Results are cached to avoid reloading.

        :param path: Path to the SVG file.
        :param width: Desired width after resizing.
        :param height: Desired height after resizing.
        :return: Pygame Surface containing the scaled SVG.
        """
        cache_key = f"{path}_{width}_{height}"

        if cache_key not in cls._sprites:
            # Load SVG using pygame (pygame 2.0+ supports SVG)
            svg_surface = pygame.image.load(path)
            # Scale to desired size
            scaled_surface = pygame.transform.smoothscale(svg_surface, (width, height))
            cls._sprites[cache_key] = scaled_surface

        return cls._sprites[cache_key]

    @classmethod
    def load_all_sprites(cls) -> None:
        """
        Preload all game sprites into cache.
        Call this at game initialization to avoid loading during gameplay.
        """
        cls.load_sprite(c.ASSET_PATH_DINO, c.DINO_WIDTH, c.DINO_HEIGHT)
        cls.load_sprite(c.ASSET_PATH_FLOOR, c.FLOOR_WIDTH, c.FLOOR_HEIGHT)
        cls.load_sprite(c.ASSET_PATH_CACTUS, c.CACTUS_WIDTH, c.CACTUS_HEIGHT)
        cls.load_svg(c.ASSET_PATH_HEART, c.HEART_WIDTH, c.HEART_HEIGHT)

    @classmethod
    def get_dino_sprite(cls) -> pygame.Surface:
        """
        Get the dino sprite.

        :return: Pygame Surface containing the dino sprite.
        """
        return cls.load_sprite(c.ASSET_PATH_DINO, c.DINO_WIDTH, c.DINO_HEIGHT)

    @classmethod
    def get_floor_sprite(cls) -> pygame.Surface:
        """
        Get the floor sprite.

        :return: Pygame Surface containing the floor sprite.
        """
        return cls.load_sprite(c.ASSET_PATH_FLOOR, c.FLOOR_WIDTH, c.FLOOR_HEIGHT)

    @classmethod
    def get_cactus_sprite(cls) -> pygame.Surface:
        """
        Get the cactus sprite.

        :return: Pygame Surface containing the cactus sprite.
        """
        return cls.load_sprite(c.ASSET_PATH_CACTUS, c.CACTUS_WIDTH, c.CACTUS_HEIGHT)

    @classmethod
    def get_heart_sprite(cls) -> pygame.Surface:
        """
        Get the heart sprite.

        :return: Pygame Surface containing the heart sprite.
        """
        return cls.load_svg(c.ASSET_PATH_HEART, c.HEART_WIDTH, c.HEART_HEIGHT)

    @classmethod
    def clear_cache(cls) -> None:
        """
        Clear all cached resources.
        Useful for cleanup or when switching contexts.
        """
        cls._sprites.clear()
        cls._fonts.clear()
