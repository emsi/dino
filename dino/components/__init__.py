"""
ECS Components for the Dino game.
"""

from .transform import Position
from .renderable import Sprite, Text
from .menu import MenuItem, Selected
from .physics import Velocity, Gravity, Hitbox
from .gameplay import Obstacle, Player, ScrollingObject, GameOver, Score, Lives, Scored, Invulnerable

__all__ = [
    "Position", "Sprite", "Text", "MenuItem", "Selected",
    "Velocity", "Gravity", "Hitbox",
    "Obstacle", "Player", "ScrollingObject", "GameOver", "Score", "Lives", "Scored", "Invulnerable"
]
