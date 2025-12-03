"""
Difficulty settings for Tetris game.
Controls game speed, block drop rate, and scoring multipliers.
"""


class Difficulty:
    """Represents a difficulty level with associated settings."""

    def __init__(self, name, speed_multiplier, drop_interval, score_multiplier):
        """
        Initialize a difficulty level.

        Args:
            name (str): Display name (e.g., "Easy", "Normal", "Hard")
            speed_multiplier (float): Controls game speed (1.0 = normal, 0.7 = slower, 1.5 = faster)
            drop_interval (int): Milliseconds between automatic block drops (lower = faster)
            score_multiplier (float): Score multiplier (1.0 = normal points, 1.5 = 50% bonus, etc.)
        """
        self.name = name
        self.speed_multiplier = speed_multiplier
        self.drop_interval = drop_interval
        self.score_multiplier = score_multiplier

    def __str__(self):
        return self.name

    def __repr__(self):
        return f"Difficulty(name='{self.name}', speed={self.speed_multiplier}, interval={self.drop_interval})"


# Define difficulty levels
EASY = Difficulty(name="Easy", speed_multiplier=0.5, drop_interval=700, score_multiplier=0.5)
NORMAL = Difficulty(name="Normal", speed_multiplier=1.0, drop_interval=400, score_multiplier=1.0)
HARD = Difficulty(name="Hard", speed_multiplier=1.8, drop_interval=200, score_multiplier=2.0)

# List of all difficulties (for menu selection)
DIFFICULTIES = [EASY, NORMAL, HARD]


def get_difficulty_by_name(name):
    """Retrieve difficulty by name."""
    for diff in DIFFICULTIES:
        if diff.name.lower() == name.lower():
            return diff
    return NORMAL  # default
