"""
UI rendering helpers for Tetris game.
Handles all drawing operations to centralize rendering logic.
"""

import pygame
from src.utils.colors import Colors


def draw_text_center(surface, text, font, color, center):
    """Helper to render and center text on screen."""
    surf = font.render(text, True, color)
    rect = surf.get_rect(center=center)
    surface.blit(surf, rect)
    return rect


def draw_button(surface, rect, text, font, is_selected=False):
    """Draw a menu button with text."""
    color = Colors.light_blue if is_selected else Colors.dark_blue
    pygame.draw.rect(surface, color, rect, 0, 8)
    draw_text_center(surface, text, font, Colors.white, rect.center)


def draw_menu_background(surface):
    """Clear screen with dark blue background."""
    surface.fill(Colors.dark_blue)


def draw_game_hud(surface, score, title_font, score_rect, next_rect, score_surface, next_surface, game_over=False):
    """Draw game HUD (score, next block, game over text)."""
    score_value_surface = title_font.render(str(score), True, Colors.white)
    
    surface.blit(score_surface, (365, 20, 50, 50))
    surface.blit(next_surface, (375, 180, 50, 50))
    
    if game_over:
        game_over_surface = title_font.render("GAME OVER", True, Colors.white)
        surface.blit(game_over_surface, (320, 450, 50, 50))
    
    pygame.draw.rect(surface, Colors.light_blue, score_rect, 0, 10)
    surface.blit(score_value_surface, score_value_surface.get_rect(
        centerx=score_rect.centerx,
        centery=score_rect.centery
    ))
    pygame.draw.rect(surface, Colors.light_blue, next_rect, 0, 10)


def draw_quit_button(surface, quit_rect, title_font):
    """Draw quit button in bottom right."""
    pygame.draw.rect(surface, Colors.red, quit_rect, 0, 10)
    quit_surface = title_font.render("QUIT", True, Colors.white)
    surface.blit(quit_surface, quit_surface.get_rect(center=quit_rect.center))


def draw_difficulty_indicator(surface, difficulty, x=10, y=10):
    """Draw difficulty indicator with color based on difficulty level."""
    font = pygame.font.Font(None, 20)
    
    # Color based on difficulty
    if difficulty.name == "Easy":
        color = Colors.green
    elif difficulty.name == "Normal":
        color = Colors.yellow
    else:  # Hard
        color = Colors.red
    
    text = f"Difficulty: {difficulty.name}"
    surf = font.render(text, True, color)
    surface.blit(surf, (x, y))
    
    return surf.get_rect(topleft=(x, y))
