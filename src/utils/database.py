import mysql.connector
from mysql.connector import Error
from datetime import datetime

# Cấu hình mặc định khi dùng XAMPP
DB_HOST = "localhost"
DB_USER = "root"
DB_PASSWORD = ""        # Mặc định XAMPP không có password
DB_NAME = "tetris_db"


def get_connection():
    """Tạo kết nối đến MySQL Database."""
    try:
        connection = mysql.connector.connect(
            host=DB_HOST,
            user=DB_USER,
            password=DB_PASSWORD,
            database=DB_NAME
        )
        return connection

    except Error as e:
        print("❌ Database connection error:", e)
        return None


def save_game_history(score, difficulty):
    """
    Lưu lịch sử chơi vào database.
    """
    connection = get_connection()
    if connection is None:
        print("⚠ Không thể kết nối database, bỏ qua việc lưu lịch sử.")
        return

    try:
        cursor = connection.cursor()
        query = """
            INSERT INTO game_history (score, difficulty, created_at)
            VALUES (%s, %s, %s)
        """
        cursor.execute(query, (score, difficulty, datetime.now()))
        connection.commit()
        cursor.close()
        connection.close()
        print("✅ Đã lưu lịch sử chơi vào database!")

    except Error as e:
        print("❌ Lỗi khi lưu lịch sử:", e)
