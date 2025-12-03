#config.py
"""
Configuration file for Tetris game optimization and performance settings.
"""

# Display settings
WINDOW_WIDTH = 500
WINDOW_HEIGHT = 620
FPS_GAME = 60  # Game loop FPS (keep high for smooth gameplay)
FPS_MENU = 30  # Menu FPS (lower to save CPU)

# Performance settings
ENABLE_VSYNC = True  # Sync with monitor refresh rate
MAX_FRAME_SKIP = 2  # Max frames to skip if running slow
USE_DIRTY_RECT = False  # Use dirty rectangle optimization (experimental)

# Audio settings
AUDIO_ENABLED = True
AUDIO_VOLUME = 0.7  # 0.0 to 1.0

# Debug settings
DEBUG_FPS = False  # Show FPS counter
DEBUG_LAG = False  # Show lag warnings
