"""
Gameplay processors for player input, scrolling, spawning, and collision.
"""

import esper
import pygame
import random
from typing import Callable
from ..components import (
    Position, Velocity, ScrollingObject, Obstacle, Player,
    Hitbox, GameOver, Sprite, Score, Lives, Scored, Invulnerable
)
from ..resources import Resources
from .. import constants as c


class PlayerInputProcessor(esper.Processor):
    """
    Processor for handling player jump input.
    """

    def process(self) -> None:
        """
        Handle jump input (SPACE key).
        """
        # Don't process input if game is over
        if list(esper.get_component(GameOver)):
            return

        keys = pygame.key.get_pressed()

        # Find player entity
        for ent, (pos, vel, player) in esper.get_components(Position, Velocity, Player):
            # Jump only if on ground
            if keys[pygame.K_SPACE] and pos.y >= c.GROUND_Y:
                vel.y = c.JUMP_VELOCITY


class ScrollingProcessor(esper.Processor):
    """
    Processor for scrolling objects (floor, obstacles).
    """

    def process(self) -> None:
        """
        Apply scrolling to all ScrollingObject entities.
        """
        # Don't scroll if game is over
        if list(esper.get_component(GameOver)):
            return

        for ent, (pos, scroll) in esper.get_components(Position, ScrollingObject):
            pos.x += scroll.speed


class SpawnProcessor(esper.Processor):
    """
    Processor for spawning cacti at random intervals.
    """

    def __init__(self):
        """
        Initialize spawn processor.
        """
        self.frames_until_spawn = random.randint(c.CACTUS_SPAWN_MIN, c.CACTUS_SPAWN_MAX)

    def process(self) -> None:
        """
        Spawn cacti at random intervals.
        """
        # Don't spawn if game is over
        if list(esper.get_component(GameOver)):
            return

        self.frames_until_spawn -= 1

        if self.frames_until_spawn <= 0:
            self._spawn_cactus()
            self.frames_until_spawn = random.randint(c.CACTUS_SPAWN_MIN, c.CACTUS_SPAWN_MAX)

    def _spawn_cactus(self) -> None:
        """
        Create a new cactus entity at the right edge of the screen.
        """
        cactus = esper.create_entity()
        esper.add_component(cactus, Position(c.SCREEN_WIDTH, c.CACTUS_Y))
        esper.add_component(cactus, Sprite(Resources.get_cactus_sprite()))
        esper.add_component(cactus, ScrollingObject(c.SCROLL_SPEED))
        esper.add_component(cactus, Obstacle())
        esper.add_component(
            cactus,
            Hitbox(
                c.CACTUS_WIDTH,
                c.CACTUS_HEIGHT,
                c.CACTUS_HITBOX_SHRINK_LEFT,
                c.CACTUS_HITBOX_SHRINK_RIGHT,
                c.CACTUS_HITBOX_SHRINK_TOP,
                c.CACTUS_HITBOX_SHRINK_BOTTOM
            )
        )


class CleanupProcessor(esper.Processor):
    """
    Processor for removing off-screen entities.
    """

    def process(self) -> None:
        """
        Remove entities that have scrolled off-screen.
        Only deletes obstacles, not floor tiles.
        """
        for ent, (pos, obstacle) in esper.get_components(Position, Obstacle):
            if pos.x < c.CACTUS_DESTROY_X:
                esper.delete_entity(ent)


class CollisionProcessor(esper.Processor):
    """
    Processor for detecting collisions between player and obstacles.
    Uses forgiving hitboxes for better gameplay feel.
    """

    def process(self) -> None:
        """
        Check for collisions between player and obstacles.
        """
        # Don't check collisions if game is already over
        if list(esper.get_component(GameOver)):
            return

        # Get player components
        player_entities = [(ent, pos, hitbox, lives) for ent, (pos, hitbox, lives, player)
                          in esper.get_components(Position, Hitbox, Lives, Player)]

        if not player_entities:
            return

        player_ent, player_pos, player_hitbox, player_lives = player_entities[0]

        # Skip collision if player is invulnerable
        if esper.has_component(player_ent, Invulnerable):
            return

        player_rect = player_hitbox.get_rect(player_pos.x, player_pos.y)

        # Check against all obstacles
        for ent, (obs_pos, obs_hitbox, obstacle) in esper.get_components(Position, Hitbox, Obstacle):
            obs_rect = obs_hitbox.get_rect(obs_pos.x, obs_pos.y)

            if self._check_collision(player_rect, obs_rect):
                self._handle_collision(player_ent, player_lives, ent)
                break

    def _check_collision(
        self,
        rect1: tuple[float, float, float, float],
        rect2: tuple[float, float, float, float]
    ) -> bool:
        """
        Check if two rectangles overlap.

        :param rect1: First rectangle (left, top, right, bottom).
        :param rect2: Second rectangle (left, top, right, bottom).
        :return: True if rectangles overlap.
        """
        left1, top1, right1, bottom1 = rect1
        left2, top2, right2, bottom2 = rect2

        return not (right1 < left2 or right2 < left1 or bottom1 < top2 or bottom2 < top1)

    def _handle_collision(self, player_ent: int, player_lives: Lives, obstacle_ent: int) -> None:
        """
        Handle collision between player and obstacle.
        Decreases lives, adds invulnerability, and removes obstacle.

        :param player_ent: Player entity ID.
        :param player_lives: Player's Lives component.
        :param obstacle_ent: Obstacle entity ID.
        """
        # Decrease lives
        player_lives.count -= 1

        # Delete the obstacle
        esper.delete_entity(obstacle_ent)

        # Add invulnerability frames
        esper.add_component(player_ent, Invulnerable(c.INVULNERABILITY_FRAMES))

        # Check if game over
        if player_lives.count <= 0:
            self._trigger_game_over()

    def _trigger_game_over(self) -> None:
        """
        Create a GameOver entity to trigger game over state.
        """
        game_over_entity = esper.create_entity()
        esper.add_component(game_over_entity, GameOver())


class GameOverInputProcessor(esper.Processor):
    """
    Processor for handling input during game over state.
    """

    def __init__(self, on_return_to_menu: Callable[[], None]):
        """
        Initialize game over input processor.

        :param on_return_to_menu: Callback to return to menu.
        """
        self.on_return_to_menu = on_return_to_menu

    def process(self) -> None:
        """
        Check for any key press to return to menu.
        """
        # Only process if game is over
        if not esper.get_component(GameOver):
            return

        # Check for any key press
        keys = pygame.key.get_pressed()
        if any(keys):
            self.on_return_to_menu()


class ScoringProcessor(esper.Processor):
    """
    Processor for tracking score when player passes obstacles.
    """

    def process(self) -> None:
        """
        Check if player has passed any obstacles and increase score.
        """
        # Don't update score if game is over
        if list(esper.get_component(GameOver)):
            return

        # Get player position
        player_entities = [(ent, pos, score) for ent, (pos, score, player)
                          in esper.get_components(Position, Score, Player)]

        if not player_entities:
            return

        player_ent, player_pos, player_score = player_entities[0]
        player_right = player_pos.x + c.DINO_WIDTH

        # Check all obstacles
        for ent, (obs_pos, obstacle) in esper.get_components(Position, Obstacle):
            # Check if player has passed this obstacle
            if player_right > obs_pos.x + c.CACTUS_WIDTH:
                # If not already scored, add points
                if not esper.has_component(ent, Scored):
                    player_score.value += c.SCORE_POINTS_PER_CACTUS
                    esper.add_component(ent, Scored())


class InvulnerabilityProcessor(esper.Processor):
    """
    Processor for managing player invulnerability frames after taking damage.
    """

    def process(self) -> None:
        """
        Decrease invulnerability timer each frame.
        """
        for ent, (player, invuln) in esper.get_components(Player, Invulnerable):
            invuln.frames_remaining -= 1
            if invuln.frames_remaining <= 0:
                esper.remove_component(ent, Invulnerable)
