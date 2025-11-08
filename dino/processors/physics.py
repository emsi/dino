"""
Physics processors for movement and gravity.
"""

import esper
from ..components import Position, Velocity, Gravity
from .. import constants as c


class MovementProcessor(esper.Processor):
    """
    Processor that applies velocity to position.
    """

    def process(self) -> None:
        """
        Update positions based on velocities.
        """
        for ent, (pos, vel) in esper.get_components(Position, Velocity):
            pos.x += vel.x
            pos.y += vel.y


class GravityProcessor(esper.Processor):
    """
    Processor that applies gravity to entities.
    """

    def process(self) -> None:
        """
        Apply gravity acceleration to entities with Gravity component.
        Clamp position to ground level.
        """
        for ent, (pos, vel, grav) in esper.get_components(Position, Velocity, Gravity):
            # Apply gravity to velocity
            vel.y += grav.acceleration

            # Clamp to ground only when falling
            if pos.y >= c.GROUND_Y:
                pos.y = c.GROUND_Y
                if vel.y > 0:  # Only reset velocity when falling, not jumping
                    vel.y = 0.0
