import pygame
import sys
from src.utils.colors import Colors
from src.utils.config import FPS_MENU
from src.utils.database import get_connection
from src.ui.ui_helpers import draw_text_center, draw_button


def load_history_data():
    """Lấy danh sách lịch sử từ MySQL theo điểm cao nhất"""
    conn = get_connection()
    if conn is None:
        return ["Không thể kết nối database!"]

    try:
        cur = conn.cursor()
        
        # ❗ Sắp xếp theo score từ cao → thấp, sau đó theo thời gian
        cur.execute("""
            SELECT score, difficulty, created_at
            FROM game_history
            ORDER BY score DESC, created_at DESC
            LIMIT 10
        """)
        
        rows = cur.fetchall()
        conn.close()

        if not rows:
            return ["Chưa có lịch sử lưu!"]

        return [
            f"{i+1}. Score: {score} | {difficulty} | {created_at.strftime('%H:%M:%S %d-%m-%Y')}"
            for i, (score, difficulty, created_at) in enumerate(rows)
        ]

    except Exception as e:
        return [f"Lỗi truy vấn database: {e}"]


def show_history_menu(screen, clock):
    """Hiển thị danh sách 10 điểm cao nhất với UI đẹp"""
    history = load_history_data()

    title_font = pygame.font.Font(None, 60)
    list_font = pygame.font.Font(None, 28)
    small_font = pygame.font.Font(None, 22)

    WIDTH, HEIGHT = screen.get_size()

    panel_width = 500
    panel_height = 450
    panel_x = (WIDTH - panel_width) // 2
    panel_y = 80

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.KEYDOWN:
                if event.key in [pygame.K_ESCAPE, pygame.K_RETURN]:
                    return

        screen.fill(Colors.dark_blue)

        draw_text_center(screen, "TOP HIGH SCORES", title_font, Colors.white, (WIDTH // 2, 40))

        panel_rect = pygame.Rect(panel_x, panel_y, panel_width, panel_height)
        pygame.draw.rect(screen, (255, 255, 255, 20), panel_rect, border_radius=20)
        pygame.draw.rect(screen, Colors.white, panel_rect, width=2, border_radius=20)

        y = panel_y + 30
        zebra_colors = [(240, 240, 255), (225, 225, 240)]

        for i, line in enumerate(history):
            row_color = zebra_colors[i % 2]
            row_rect = pygame.Rect(panel_x + 10, y, panel_width - 20, 35)
            pygame.draw.rect(screen, row_color, row_rect, border_radius=10)

            draw_text_center(screen, line, list_font, Colors.dark_blue, (WIDTH // 2, y + 18))
            y += 40

        draw_text_center(screen, "Press ESC to go back", small_font, Colors.white, (WIDTH // 2, HEIGHT - 40))

        pygame.display.update()
        clock.tick(FPS_MENU)
