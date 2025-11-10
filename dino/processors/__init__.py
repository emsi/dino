"""
ECS Processors (Systems) for the Dino game.
"""

from .rendering import RenderingProcessor
from .input import MenuInputProcessor
from .physics import MovementProcessor, GravityProcessor
from .gameplay import (
    PlayerInputProcessor, ScrollingProcessor, SpawnProcessor,
    CleanupProcessor, CollisionProcessor, GameOverInputProcessor,
    ScoringProcessor, InvulnerabilityProcessor
)

__all__ = [
    "RenderingProcessor", "MenuInputProcessor",
    "MovementProcessor", "GravityProcessor",
    "PlayerInputProcessor", "ScrollingProcessor", "SpawnProcessor",
    "CleanupProcessor", "CollisionProcessor", "GameOverInputProcessor",
    "ScoringProcessor", "InvulnerabilityProcessor"
]
