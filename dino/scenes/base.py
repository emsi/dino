"""
Base scene class providing common scene functionality.
"""

from abc import ABC, abstractmethod
import pygame


class BaseScene(ABC):
    """
    Abstract base class for all game scenes.
    Provides structure for scene lifecycle: setup, run, cleanup.
    """

    def __init__(self, screen: pygame.Surface, clock: pygame.time.Clock):
        """
        Initialize base scene.

        :param screen: Pygame display surface.
        :param clock: Pygame clock for frame rate control.
        """
        self.screen = screen
        self.clock = clock
        self.running = True

    @abstractmethod
    def setup(self) -> None:
        """
        Setup the scene: create entities, register processors, etc.
        Called once when scene starts.
        """
        pass

    @abstractmethod
    def cleanup(self) -> None:
        """
        Cleanup the scene: remove processors, clear entities, etc.
        Called once when scene ends.
        """
        pass

    @abstractmethod
    def handle_events(self) -> None:
        """
        Handle pygame events (quit, etc.).
        Called each frame.
        """
        pass

    @abstractmethod
    def update(self) -> None:
        """
        Update game logic.
        Called each frame.
        """
        pass

    def run(self) -> None:
        """
        Main scene loop.
        Handles events, updates, and maintains frame rate.
        """
        self.setup()

        while self.running:
            self.handle_events()
            self.update()
            self.clock.tick(self._get_fps())

        self.cleanup()

    @abstractmethod
    def _get_fps(self) -> int:
        """
        Get target frames per second for this scene.

        :return: Target FPS value.
        """
        pass
