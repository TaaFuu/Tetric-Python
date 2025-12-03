import pygame
import sys
from src.core.game import Game
from src.utils.colors import Colors
from src.utils.config import FPS_GAME
from src.ui.ui_helpers import draw_difficulty_indicator
from src.utils.database import save_game_history


def run_game_loop(screen, clock, music_on=True, difficulty=None):

    if difficulty is None:
        from src.utils.difficulty import NORMAL
        difficulty = NORMAL

    # -----------------------
    # Tạo game mới
    # -----------------------
    def start_new_game():
        game = Game(music_on, difficulty.score_multiplier)
        pygame.time.set_timer(GAME_UPDATE, difficulty.drop_interval)
        return game

    GAME_UPDATE = pygame.USEREVENT
    game = start_new_game()

    # fonts
    title_font = pygame.font.Font(None, 40)
    score_surface = title_font.render("Score", True, Colors.white)
    next_surface = title_font.render("Next", True, Colors.white)
    game_over_surface = title_font.render("GAME OVER", True, Colors.white)

    score_rect = pygame.Rect(320, 55, 170, 60)
    next_rect = pygame.Rect(320, 215, 170, 180)

    score_saved = False

    while True:

        quit_rect = pygame.Rect(350, 520, 100, 50)

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            # =============================
            #       GAME OVER
            # =============================
            if game.game_over:

                # Lưu điểm duy nhất 1 lần
                if not score_saved:
                    try:
                        save_game_history(
                            score=game.score,
                            difficulty=difficulty.name if hasattr(difficulty, "name") else "Unknown"
                        )
                        print(">>> Lưu lịch sử ván thua thành công!")
                    except Exception as e:
                        print("Lỗi lưu điểm:", e)
                    score_saved = True

                # Phím khi game over
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_SPACE:
                        # Reset game
                        game = start_new_game()
                        score_saved = False
                        continue

                    if event.key == pygame.K_ESCAPE:
                        return "quit_game"

                # Bỏ qua các event khác
                continue

            # =============================
            #       GAME ĐANG CHẠY
            # =============================
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT:
                    game.move_left()
                elif event.key == pygame.K_RIGHT:
                    game.move_right()
                elif event.key == pygame.K_DOWN:
                    game.move_down()
                    game.update_score(0, 1)
                elif event.key == pygame.K_UP:
                    game.rotate()
                elif event.key == pygame.K_SPACE:
                    game.hard_drop()
                elif event.key == pygame.K_ESCAPE:
                    return "quit_game"

            # Auto drop
            if event.type == GAME_UPDATE:
                if not game.game_over:
                    game.move_down()

            # Quit button
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                if quit_rect.collidepoint(event.pos):
                    return "quit_game"

        # =====================================
        # DRAW
        # =====================================
        screen.fill(Colors.dark_blue)

        score_value_surface = title_font.render(str(game.score), True, Colors.white)

        screen.blit(score_surface, (365, 20))
        screen.blit(next_surface, (375, 180))

        draw_difficulty_indicator(screen, difficulty, x=10, y=10)

        pygame.draw.rect(screen, Colors.red, quit_rect, 0, 10)
        quit_surface = title_font.render("QUIT", True, Colors.white)
        screen.blit(quit_surface, quit_surface.get_rect(center=quit_rect.center))

        pygame.draw.rect(screen, Colors.light_blue, score_rect, 0, 10)
        screen.blit(score_value_surface, score_value_surface.get_rect(center=score_rect.center))

        pygame.draw.rect(screen, Colors.light_blue, next_rect, 0, 10)

        game.draw(screen)

        pygame.display.update()
        clock.tick(FPS_GAME)
