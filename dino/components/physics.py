"""
Physics-related components for movement and collision.
"""

from dataclasses import dataclass


@dataclass
class Velocity:
    """
    Component for entity velocity.

    :param x: Horizontal velocity.
    :param y: Vertical velocity.
    """
    x: float = 0.0
    y: float = 0.0


@dataclass
class Gravity:
    """
    Component marking an entity as affected by gravity.

    :param acceleration: Downward acceleration per frame.
    """
    acceleration: float = 0.6


@dataclass
class Hitbox:
    """
    Component defining collision rectangle with per-side shrinking.
    Each shrink value reduces hitbox size from that edge, creating
    forgiving hitboxes for better gameplay feel.

    :param width: Original sprite width.
    :param height: Original sprite height.
    :param shrink_left: Pixels to shrink from left edge.
    :param shrink_right: Pixels to shrink from right edge.
    :param shrink_top: Pixels to shrink from top edge.
    :param shrink_bottom: Pixels to shrink from bottom edge.
    """
    width: int
    height: int
    shrink_left: int = 0
    shrink_right: int = 0
    shrink_top: int = 0
    shrink_bottom: int = 0

    def get_rect(self, x: float, y: float) -> tuple[float, float, float, float]:
        """
        Get collision rectangle coordinates.

        :param x: Entity x position.
        :param y: Entity y position.
        :return: Tuple of (left, top, right, bottom).
        """
        left = x + self.shrink_left
        top = y + self.shrink_top
        right = x + self.width - self.shrink_right
        bottom = y + self.height - self.shrink_bottom
        return (left, top, right, bottom)
