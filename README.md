# Python Tetris Game

A classic Tetris game implementation using Pygame with modular architecture, difficulty levels, and customizable settings.

## 📁 Project Structure

```
Python-Tetris-Game-Pygame/
│
├── main.py                          # Entry point - initializes game and manages game loop
│
├── src/                             # Source code directory
│   ├── __init__.py
│   │
│   ├── core/                        # Core game logic
│   │   ├── __init__.py
│   │   ├── game.py                  # Main Game class with logic
│   │   ├── grid.py                  # Grid management
│   │   ├── block.py                 # Block base class
│   │   ├── blocks.py                # Block types (I, J, L, O, S, T, Z)
│   │   ├── position.py              # Position helper class
│   │
│   ├── ui/                          # User interface and rendering
│   │   ├── __init__.py
│   │   ├── menu.py                  # Menu system (start, difficulty, options)
│   │   ├── game_loop.py             # Main game loop with rendering
│   │   ├── ui_helpers.py            # UI drawing functions
│   │   └── audio.py                 # Audio management
│   │
│   └── utils/                       # Utilities and configuration
│       ├── __init__.py
│       ├── config.py                # Game configuration (FPS, window size, audio)
│       ├── colors.py                # Color definitions
│       ├── difficulty.py            # Difficulty levels and settings
│       └── input_handler.py         # Input event handling
│
├── Sounds/                          # Audio files
│   ├── music.ogg
│   ├── rotate.ogg
│   └── clear.ogg
│
├── requirements.txt                 # Python dependencies
└── README.md                        # This file
```

## 🎮 Game Features

- **Menu System**: Start game, select difficulty, toggle music, exit
- **3 Difficulty Levels**:
  - Easy: 700ms drop interval, 0.5x score multiplier (green indicator)
  - Normal: 400ms drop interval, 1.0x score multiplier (yellow indicator)
  - Hard: 200ms drop interval, 2.0x score multiplier (red indicator)
- **Score Tracking**: Points for line clears with difficulty multipliers
- **Next Block Preview**: Shows upcoming block
- **Game Over Detection**: Handles end-of-game state
- **Audio System**: Background music + sound effects with fallback if files missing

## 🎯 Controls

### Menu
- **↑/↓**: Navigate menu items
- **Enter**: Select option
- **Click**: Click menu buttons with mouse
- **ESC**: Go back in submenus

### Game
- **←/→**: Move block left/right
- **↓**: Soft drop (move down 1 line, +1 point)
- **↑**: Rotate block
- **Space**: Hard drop (instant drop, +2 points per line)
- **ESC**: Return to menu
- **QUIT Button**: Return to menu (red button in bottom right)

### Game Over
- **Any Key**: Restart current game

## 📦 Installation

### Prerequisites
- Python 3.8+
- Pygame 2.6.1+

### Setup
1. Clone or download the project
2. Create a virtual environment (optional but recommended):
   ```bash
   python -m venv .venv
   # Windows
   .venv\Scripts\activate
   # Linux/Mac
   source .venv/bin/activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## 🚀 Running the Game

```bash
python main.py
```

## 🔧 Configuration

Edit `src/utils/config.py` to customize:
- Window size (WINDOW_WIDTH, WINDOW_HEIGHT)
- FPS settings (FPS_GAME, FPS_MENU)
- Audio settings (AUDIO_ENABLED, AUDIO_VOLUME)
- Performance options

## 🎨 Color Scheme

- Dark Blue (#2C2C7F): Background
- Light Blue (#3B55A2): UI elements, buttons
- Red (#E81212): QUIT button
- Green (#2FE617): Easy difficulty
- Yellow (#EDEA04): Normal difficulty
- Red (#E81212): Hard difficulty

## 🔊 Audio

- Background music: plays during menu and game (toggleable)
- Sound effects:
  - Rotate sound: plays when block rotates
  - Clear sound: plays when lines are cleared
  - Hard drop sound: plays with hard drop
- Audio fallback: if sound files missing, game runs silently

## 🏗️ Architecture

### Modular Design
- **Separation of Concerns**: Game logic, UI, audio, and configuration separated
- **Menu/Game FPS**: Menu at 30 FPS to save CPU, game at 60 FPS for smooth gameplay
- **AudioManager**: Centralized audio handling with silent fallback
- **Configuration**: All settings in one place for easy customization

### Game Loop
1. Menu system (keyboard/mouse navigation)
2. Difficulty selection
3. Game loop (input → update → render)
4. Return to menu option for continuous play

## 🐛 Troubleshooting

### Game won't start
- Ensure Python 3.8+ is installed: `python --version`
- Install pygame: `pip install pygame`
- Check for any error messages in console

### No sound
- Ensure `.ogg` files exist in `Sounds/` directory
- Audio system has automatic fallback for missing files
- Check AUDIO_ENABLED in `src/utils/config.py`

### Game runs slowly
- Check FPS_GAME setting (default 60)
- Close other applications
- Reduce window size in config.py

### Import errors
- Ensure virtual environment is activated
- Run `pip install -r requirements.txt`
- Check Python path with `python -m sys`

## 📝 Notes

- The menu runs at 30 FPS and game at 60 FPS for optimal performance
- Scores are calculated with difficulty multiplier:
  - Easy: × 0.5
  - Normal: × 1.0
  - Hard: × 2.0
- Line clears: 100 points (1 line), 300 points (2 lines), 500 points (3 lines)
- Hard drop bonus: +2 points per line fallen

## 📄 License

Free to use and modify for educational and personal projects.

## 🙏 Acknowledgments

- Pygame library for graphics and sound
- Classic Tetris game design
- Community feedback and testing
