"""
Input handling for Tetris game.
Centralized keyboard and mouse event processing.
"""

import pygame
import sys


def handle_menu_input(event, selected_items_count):
    """
    Handle menu navigation input.
    
    Returns:
        'up' | 'down' | 'select' | 'escape' | None
    """
    if event.type == pygame.KEYDOWN:
        if event.key == pygame.K_UP:
            return 'up'
        elif event.key == pygame.K_DOWN:
            return 'down'
        elif event.key == pygame.K_RETURN or event.key == pygame.K_SPACE:
            return 'select'
        elif event.key == pygame.K_ESCAPE:
            return 'escape'
    return None


def handle_mouse_click_on_rect(event, rect):
    """
    Check if mouse clicked on a specific rectangle.
    
    Returns:
        True if clicked, False otherwise
    """
    if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
        mx, my = event.pos
        return rect.collidepoint(mx, my)
    return False


def handle_game_input(event):
    """
    Handle in-game keyboard input.
    
    Returns:
        'left' | 'right' | 'down' | 'up' | 'space' | 'escape' | 'reset' | None
    """
    if event.type == pygame.KEYDOWN:
        if event.key == pygame.K_LEFT:
            return 'left'
        elif event.key == pygame.K_RIGHT:
            return 'right'
        elif event.key == pygame.K_DOWN:
            return 'down'
        elif event.key == pygame.K_UP:
            return 'up'
        elif event.key == pygame.K_SPACE:
            return 'space'
        elif event.key == pygame.K_ESCAPE:
            return 'escape'
        elif event.key in (pygame.K_r, pygame.K_RETURN) and True:  # Game over state check
            return 'reset'
    return None


def check_quit_event(event):
    """Check if window close button was clicked."""
    return event.type == pygame.QUIT
