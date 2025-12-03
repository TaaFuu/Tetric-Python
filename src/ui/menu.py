# menu.py
import pygame
import sys
from src.utils.colors import Colors
from src.utils.difficulty import DIFFICULTIES
from src.utils.config import FPS_MENU
from src.ui.ui_helpers import draw_text_center, draw_button, draw_menu_background
from src.ui.history_menu import show_history_menu


def show_menu(screen, clock):
    """
    Simple menu loop. Returns a tuple (action, music_on, difficulty).
    action: 'start' | 'quit'
    music_on: bool
    difficulty: Difficulty object
    """
    menu_items = ["Start", "Difficulty", "Options", "Save History", "Quit"]
    selected = 0
    music_on = True
    difficulty = DIFFICULTIES[1]  # Default to Normal

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP:
                    selected = (selected - 1) % len(menu_items)
                elif event.key == pygame.K_DOWN:
                    selected = (selected + 1) % len(menu_items)
                elif event.key == pygame.K_RETURN or event.key == pygame.K_SPACE:
                    choice = menu_items[selected]
                    if choice == "Start":
                        return "start", music_on, difficulty
                    elif choice == "Quit":
                        pygame.quit()
                        sys.exit()
                    elif choice == "Difficulty":
                        difficulty = show_difficulty_menu(screen, clock, difficulty)

                    elif choice == "Options":
                        music_on = show_options(screen, clock, music_on)

                    elif choice == "Save History":
                       show_history_menu(screen, clock)

            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                mx, my = event.pos
                # detect clicks on menu items
                for i, item in enumerate(menu_items):
                    item_rect = pygame.Rect(150, 200 + i * 60, 200, 50)
                    if item_rect.collidepoint(mx, my):
                        if item == "Start":
                            return "start", music_on, difficulty
                        elif item == "Quit":
                            pygame.quit()
                            sys.exit()
                        elif item == "Difficulty":
                            difficulty = show_difficulty_menu(screen, clock, difficulty)
                        elif item == "Options":
                            music_on = show_options(screen, clock, music_on)
                        elif item == "Save History":
                           show_history_menu(screen, clock)
        # draw menu
        draw_menu_background(screen)
        draw_text_center(screen, "PYTHON TETRIS", pygame.font.Font(None, 60), Colors.white, (250, 80))

        # show current difficulty
        draw_text_center(screen, f"Difficulty: {difficulty.name}", pygame.font.Font(None, 24), Colors.white, (250, 140))

        title_font = pygame.font.Font(None, 40)
        for i, item in enumerate(menu_items):
            rect = pygame.Rect(120, 170 + i * 60, 260, 50)
            draw_button(screen, rect, item, title_font, is_selected=(i == selected))

        # hint
        draw_text_center(screen, "Use ↑/↓ to navigate, Enter to select", pygame.font.Font(None, 16), Colors.white, (250, 570))

        pygame.display.update()
        clock.tick(FPS_MENU)  # Reduce menu FPS to save CPU


def show_difficulty_menu(screen, clock, current_difficulty):
    """
    Difficulty selection menu. Returns selected Difficulty object.
    """
    selected = DIFFICULTIES.index(current_difficulty)

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP:
                    selected = (selected - 1) % len(DIFFICULTIES)
                elif event.key == pygame.K_DOWN:
                    selected = (selected + 1) % len(DIFFICULTIES)
                elif event.key == pygame.K_RETURN or event.key == pygame.K_SPACE:
                    return DIFFICULTIES[selected]
                elif event.key == pygame.K_ESCAPE:
                    return current_difficulty
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                mx, my = event.pos
                for i, diff in enumerate(DIFFICULTIES):
                    rect = pygame.Rect(150, 220 + i * 70, 200, 60)
                    if rect.collidepoint(mx, my):
                        return diff

        screen.fill(Colors.dark_blue)
        draw_text_center(screen, "Select Difficulty", pygame.font.Font(None, 50), Colors.white, (250, 120))

        title_font = pygame.font.Font(None, 40)
        for i, diff in enumerate(DIFFICULTIES):
            rect = pygame.Rect(150, 220 + i * 70, 200, 60)
            draw_button(screen, rect, diff.name, title_font, is_selected=(i == selected))

        draw_text_center(screen, "Press ESC to go back", pygame.font.Font(None, 18), Colors.white, (250, 540))

        pygame.display.update()
        clock.tick(FPS_MENU)  # Reduce menu FPS to save CPU


def show_options(screen, clock, music_on):
    """
    Options submenu. Allows toggling music on/off.
    Returns updated music_on boolean.
    """
    selected = 0
    options = [f"Music: {'On' if music_on else 'Off'}", "Back"]

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP:
                    selected = (selected - 1) % len(options)
                elif event.key == pygame.K_DOWN:
                    selected = (selected + 1) % len(options)
                elif event.key == pygame.K_RETURN or event.key == pygame.K_SPACE:
                    if selected == 0:
                        # toggle music
                        music_on = not music_on
                        options[0] = f"Music: {'On' if music_on else 'Off'}"
                    elif selected == 1:
                        return music_on
                elif event.key == pygame.K_ESCAPE:
                    return music_on
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                mx, my = event.pos
                for i in range(len(options)):
                    rect = pygame.Rect(150, 220 + i * 60, 200, 50)
                    if rect.collidepoint(mx, my):
                        if i == 0:
                            music_on = not music_on
                            options[0] = f"Music: {'On' if music_on else 'Off'}"
                        else:
                            return music_on

        screen.fill(Colors.dark_blue)
        draw_text_center(screen, "Options", pygame.font.Font(None, 50), Colors.white, (250, 120))

        title_font = pygame.font.Font(None, 40)
        for i, opt in enumerate(options):
            rect = pygame.Rect(150, 220 + i * 60, 200, 50)
            draw_button(screen, rect, opt, title_font, is_selected=(i == selected))

        draw_text_center(screen, "Press ESC to go back", pygame.font.Font(None, 18), Colors.white, (250, 540))

        pygame.display.update()
        clock.tick(FPS_MENU)  # Reduce menu FPS to save CPU
