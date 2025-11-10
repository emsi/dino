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


@dataclass
class Score:
    """
    Component tracking the player's current score.

    :param value: Current score value.
    """
    value: int = 0


@dataclass
class Lives:
    """
    Component tracking the player's remaining lives.

    :param count: Number of lives remaining.
    """
    count: int = 3


@dataclass
class Scored:
    """
    Tag component marking an obstacle that has already been scored.
    """
    pass


@dataclass
class Invulnerable:
    """
    Component marking the player as temporarily invulnerable.

    :param frames_remaining: Number of frames of invulnerability left.
    """
    frames_remaining: int = 0
