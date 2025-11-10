"""
Rendering processor for drawing all visual elements.
"""

import esper
import pygame
from ..components import Position, Sprite, Text, Selected, GameOver, Score, Lives, Player
from ..resources import Resources
from .. import constants as c


class RenderingProcessor(esper.Processor):
    """
    Processor responsible for rendering all visual elements to the screen.
    Handles background, sprites, and text rendering.
    """

    def __init__(self, screen: pygame.Surface, bg_color: tuple[int, int, int] = c.COLOR_FOREST_GREEN):
        """
        Initialize the rendering processor.

        :param screen: Pygame surface to render to.
        :param bg_color: Background color RGB tuple (default: forest green).
        """
        self.screen = screen
        self.bg_color = bg_color

    def process(self) -> None:
        """
        Process rendering for all entities with visual components.
        Executed once per frame.
        """
        # Clear screen with background color
        self.screen.fill(self.bg_color)

        # Render all sprites
        for ent, (pos, sprite) in esper.get_components(Position, Sprite):
            self.screen.blit(sprite.surface, (int(pos.x), int(pos.y)))

        # Render all text
        for ent, (pos, text) in esper.get_components(Position, Text):
            font = Resources.get_font(text.font_size)

            # Check if this is a title (larger font)
            is_title = text.font_size >= c.MENU_TITLE_FONT_SIZE

            # Check if this menu item is selected
            is_selected = esper.has_component(ent, Selected)

            if is_title:
                # Render title with shadow effect
                self._render_title(pos, text, font)
            elif is_selected:
                # Render selected menu item with background box
                self._render_selected_item(pos, text, font)
            else:
                # Render normal menu item
                self._render_normal_item(pos, text, font)

        # Render score and lives UI
        self._render_score_and_lives()

        # Render game over screen if game is over
        if esper.get_component(GameOver):
            self._render_game_over()

        # Update display
        pygame.display.update()

    def _render_title(self, pos: Position, text: Text, font: pygame.font.Font) -> None:
        """
        Render title text with shadow effect.

        :param pos: Position component.
        :param text: Text component.
        :param font: Pygame font to use.
        """
        # Render shadow (offset)
        shadow_surface = font.render(text.content, True, c.COLOR_DARK_GREEN)
        shadow_x = int(pos.x) + c.MENU_TITLE_SHADOW_OFFSET
        shadow_y = int(pos.y) + c.MENU_TITLE_SHADOW_OFFSET
        self.screen.blit(shadow_surface, (shadow_x, shadow_y))

        # Render main text
        text_surface = font.render(text.content, True, text.color)
        self.screen.blit(text_surface, (int(pos.x), int(pos.y)))

    def _render_selected_item(self, pos: Position, text: Text, font: pygame.font.Font) -> None:
        """
        Render selected menu item with background box and arrow.

        :param pos: Position component.
        :param text: Text component.
        :param font: Pygame font to use.
        """
        # Prepare text with arrow indicator
        display_text = "> " + text.content

        # Get text dimensions
        text_surface = font.render(display_text, True, c.COLOR_SELECTION_TEXT)
        text_rect = text_surface.get_rect()

        # Calculate background box dimensions
        box_x = int(pos.x) - c.MENU_SELECTION_PADDING
        box_y = int(pos.y) - c.MENU_SELECTION_PADDING
        box_width = text_rect.width + (c.MENU_SELECTION_PADDING * 2)
        box_height = text_rect.height + (c.MENU_SELECTION_PADDING * 2)

        # Draw filled background box
        pygame.draw.rect(
            self.screen,
            c.COLOR_SELECTION_BG,
            (box_x, box_y, box_width, box_height)
        )

        # Draw border
        pygame.draw.rect(
            self.screen,
            c.COLOR_WHITE,
            (box_x, box_y, box_width, box_height),
            c.MENU_SELECTION_BORDER_WIDTH
        )

        # Render text on top
        self.screen.blit(text_surface, (int(pos.x), int(pos.y)))

    def _render_normal_item(self, pos: Position, text: Text, font: pygame.font.Font) -> None:
        """
        Render normal (non-selected) menu item.

        :param pos: Position component.
        :param text: Text component.
        :param font: Pygame font to use.
        """
        # Add spacing for alignment with selected items (which have ">")
        display_text = "  " + text.content
        text_surface = font.render(display_text, True, text.color)
        self.screen.blit(text_surface, (int(pos.x), int(pos.y)))

    def _render_score_and_lives(self) -> None:
        """
        Render score in top-left and lives as hearts in top-right.
        """
        # Get player's score and lives
        player_data = [(score, lives) for ent, (score, lives, player)
                      in esper.get_components(Score, Lives, Player)]

        if not player_data:
            return

        score, lives = player_data[0]

        # Render score in top-left
        score_font = Resources.get_font(c.SCORE_FONT_SIZE)
        score_text = f"Score: {score.value}"
        score_surface = score_font.render(score_text, True, c.COLOR_BLACK)
        self.screen.blit(score_surface, (c.SCORE_X, c.SCORE_Y))

        # Render lives as heart shapes in top-right
        self._render_hearts(lives.count)

    def _render_hearts(self, count: int) -> None:
        """
        Render lives as heart sprites in top-right corner.

        :param count: Number of hearts to render.
        """
        heart_sprite = Resources.get_heart_sprite()
        start_x = c.LIVES_X - (count * c.HEART_SPACING)

        for i in range(count):
            x = start_x + (i * c.HEART_SPACING)
            self.screen.blit(heart_sprite, (x, c.LIVES_Y))

    def _render_game_over(self) -> None:
        """
        Render game over overlay with semi-transparent background.
        """
        # Create semi-transparent overlay
        overlay = pygame.Surface(c.SCREEN_SIZE)
        overlay.set_alpha(128)
        overlay.fill(c.COLOR_BLACK)
        self.screen.blit(overlay, (0, 0))

        # Render "GAME OVER" text
        game_over_font = Resources.get_font(c.GAME_OVER_FONT_SIZE)
        game_over_surface = game_over_font.render(c.GAME_OVER_TEXT, True, c.COLOR_WHITE)
        game_over_rect = game_over_surface.get_rect(center=(c.SCREEN_WIDTH // 2, c.GAME_OVER_Y))
        self.screen.blit(game_over_surface, game_over_rect)

        # Render subtitle
        subtitle_font = Resources.get_font(c.GAME_OVER_SUBTITLE_FONT_SIZE)
        subtitle_surface = subtitle_font.render(c.GAME_OVER_SUBTITLE, True, c.COLOR_WHITE)
        subtitle_rect = subtitle_surface.get_rect(center=(c.SCREEN_WIDTH // 2, c.GAME_OVER_SUBTITLE_Y))
        self.screen.blit(subtitle_surface, subtitle_rect)
