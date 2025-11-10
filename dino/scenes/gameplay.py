"""
Gameplay scene implementation.
"""

import esper
import pygame
from typing import Callable
from .base import BaseScene
from ..components import (
    Position, Sprite, Velocity, Gravity, Hitbox,
    Player, ScrollingObject, Obstacle, Score, Lives
)
from ..processors import (
    RenderingProcessor, PlayerInputProcessor, MovementProcessor,
    GravityProcessor, ScrollingProcessor, SpawnProcessor,
    CleanupProcessor, CollisionProcessor, GameOverInputProcessor,
    ScoringProcessor, InvulnerabilityProcessor
)
from ..resources import Resources
from .. import constants as c


class GameplayScene(BaseScene):
    """
    Main gameplay scene with player, obstacles, and collision detection.
    """

    def __init__(self, screen: pygame.Surface, clock: pygame.time.Clock, on_return_to_menu: Callable[[], None]):
        """
        Initialize gameplay scene.

        :param screen: Pygame display surface.
        :param clock: Pygame clock for frame rate control.
        :param on_return_to_menu: Callback to return to menu.
        """
        super().__init__(screen, clock)
        self.world_name = "gameplay"
        self.on_return_to_menu = on_return_to_menu

    def setup(self) -> None:
        """
        Setup gameplay scene: create player, floor, register processors.
        """
        # Delete old gameplay world if it exists to ensure clean state
        # (We're in "menu" world, so this is allowed per esper.md)
        if "gameplay" in esper.list_worlds():
            esper.delete_world("gameplay")

        # Switch to gameplay world context (creates fresh world)
        esper.switch_world(self.world_name)

        # Preload sprites
        Resources.load_all_sprites()

        # Create player
        self._create_player()

        # Create floor tiles
        self._create_floor()

        # Register processors in priority order (higher = earlier)
        esper.add_processor(GameOverInputProcessor(self._on_game_over_return), priority=11)
        esper.add_processor(InvulnerabilityProcessor(), priority=10)
        esper.add_processor(PlayerInputProcessor(), priority=9)
        esper.add_processor(GravityProcessor(), priority=8)
        esper.add_processor(MovementProcessor(), priority=7)
        esper.add_processor(ScrollingProcessor(), priority=6)
        esper.add_processor(SpawnProcessor(), priority=5)
        esper.add_processor(ScoringProcessor(), priority=4)
        esper.add_processor(CollisionProcessor(), priority=3)
        esper.add_processor(CleanupProcessor(), priority=2)
        esper.add_processor(RenderingProcessor(self.screen, c.COLOR_GREEN), priority=1)

    def _create_player(self) -> None:
        """
        Create the player entity with all necessary components.
        """
        player = esper.create_entity()
        esper.add_component(player, Position(c.DINO_X, c.GROUND_Y))
        esper.add_component(player, Sprite(Resources.get_dino_sprite()))
        esper.add_component(player, Velocity(0.0, 0.0))
        esper.add_component(player, Gravity(c.GRAVITY))
        esper.add_component(player, Player())
        esper.add_component(player, Score(0))
        esper.add_component(player, Lives(c.DEFAULT_LIVES))
        esper.add_component(
            player,
            Hitbox(
                c.DINO_WIDTH,
                c.DINO_HEIGHT,
                c.DINO_HITBOX_SHRINK_LEFT,
                c.DINO_HITBOX_SHRINK_RIGHT,
                c.DINO_HITBOX_SHRINK_TOP,
                c.DINO_HITBOX_SHRINK_BOTTOM
            )
        )

    def _create_floor(self) -> None:
        """
        Create scrolling floor tiles.
        """
        # Create two floor tiles for seamless scrolling
        for i in range(2):
            floor = esper.create_entity()
            x_pos = i * c.FLOOR_WIDTH
            esper.add_component(floor, Position(x_pos, c.FLOOR_Y))
            esper.add_component(floor, Sprite(Resources.get_floor_sprite()))
            esper.add_component(floor, ScrollingObject(c.SCROLL_SPEED))

        # Add a third floor tile to ensure continuous coverage
        floor3 = esper.create_entity()
        esper.add_component(floor3, Position(2 * c.FLOOR_WIDTH, c.FLOOR_Y))
        esper.add_component(floor3, Sprite(Resources.get_floor_sprite()))
        esper.add_component(floor3, ScrollingObject(c.SCROLL_SPEED))

    def cleanup(self) -> None:
        """
        Cleanup gameplay scene resources.
        """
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
        Update gameplay scene - process all registered processors.
        """
        esper.process()

        # Reset floor positions when they scroll off-screen
        self._reset_floor_positions()

    def _reset_floor_positions(self) -> None:
        """
        Reset floor tile positions to create infinite scrolling effect.
        """
        for ent, (pos, scroll) in esper.get_components(Position, ScrollingObject):
            # Check if this is a floor tile (has no Obstacle component)
            if not esper.has_component(ent, Obstacle):
                # If floor tile has scrolled completely off-screen, move it to the right
                if pos.x <= -c.FLOOR_WIDTH:
                    pos.x += c.FLOOR_WIDTH * 3

    def _get_fps(self) -> int:
        """
        Get target FPS for gameplay scene.

        :return: Target frames per second.
        """
        return c.FPS

    def _on_game_over_return(self) -> None:
        """
        Handle return to menu after game over.
        """
        self.running = False
