"""
Gameplay-specific components.
"""

from dataclasses import dataclass


@dataclass
class Obstacle:
    """
    Tag component marking an entity as an obstacle.
    """
    pass


@dataclass
class Player:
    """
    Tag component marking the player entity.
    """
    pass


@dataclass
class ScrollingObject:
    """
    Component for objects that scroll horizontally.

    :param speed: Horizontal scrolling speed (negative = left).
    """
    speed: float = -5.0


@dataclass
class GameOver:
    """
    Tag component indicating game over state.
    """
    pass
