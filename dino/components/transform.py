"""
Transform components for entity positioning.
"""

from dataclasses import dataclass


@dataclass
class Position:
    """
    Component representing 2D position.

    :param x: X coordinate.
    :param y: Y coordinate.
    """
    x: float = 0.0
    y: float = 0.0
