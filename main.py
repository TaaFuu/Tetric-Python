import pygame
import sys
from src.ui.menu import show_menu
from src.ui.game_loop import run_game_loop
from src.utils.config import WINDOW_WIDTH, WINDOW_HEIGHT, FPS_GAME

pygame.init()

screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
pygame.display.set_caption("Python Tetris")

clock = pygame.time.Clock()


if __name__ == '__main__':
    # Game loop that returns to menu when QUIT is pressed
    while True:
        action, music_on, difficulty = show_menu(screen, clock)
        if action == 'start':
            result = run_game_loop(screen, clock, music_on, difficulty)
            # If result is 'quit_game', loop back to menu
            if result == 'quit_game':
                continue
        else:  # action == 'quit'
            break
    
    pygame.quit()
    sys.exit()
