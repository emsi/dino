"""
Menu-specific components.
"""

from dataclasses import dataclass
from typing import Callable


@dataclass
class MenuItem:
    """
    Component marking an entity as a menu item.

    :param text: Display text for the menu item.
    :param action: Callable to execute when item is selected.
    """
    text: str
    action: Callable[[], None]


@dataclass
class Selected:
    """
    Tag component marking a menu item as currently selected.
    Empty dataclass used purely as a marker.
    """
    pass
