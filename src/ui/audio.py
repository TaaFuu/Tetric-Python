"""
Audio management for Tetris game.
Handles music, sound effects, and audio initialization with fallbacks.
"""

import pygame


class AudioManager:
    """Manages all game audio including music and sound effects."""

    def __init__(self, music_enabled=True):
        """
        Initialize audio manager.
        
        Args:
            music_enabled (bool): Whether background music should play
        """
        self.music_enabled = music_enabled
        self.rotate_sound = None
        self.clear_sound = None
        self.hard_drop_sound = None
        self._initialize_mixer()

    def _initialize_mixer(self):
        """Initialize pygame mixer with error handling."""
        try:
            if not pygame.mixer.get_init():
                try:
                    pygame.mixer.init()
                except Exception:
                    pass

            # Load sound effects
            self.rotate_sound = pygame.mixer.Sound("Sounds/rotate.ogg")
            self.clear_sound = pygame.mixer.Sound("Sounds/clear.ogg")
            self.hard_drop_sound = pygame.mixer.Sound("Sounds/rotate.ogg")

            # Load and play background music if enabled
            if self.music_enabled:
                pygame.mixer.music.load("Sounds/music.ogg")
                pygame.mixer.music.play(-1)
        except Exception:
            # Provide silent fallback objects
            self._setup_silent_audio()

    def _setup_silent_audio(self):
        """Setup no-op sound objects when audio fails to load."""
        class _SilentSound:
            def play(self, *args, **kwargs):
                return None

        self.rotate_sound = _SilentSound()
        self.clear_sound = _SilentSound()
        self.hard_drop_sound = _SilentSound()

    def play_rotate(self):
        """Play rotation sound."""
        if self.rotate_sound:
            self.rotate_sound.play()

    def play_clear(self):
        """Play line clear sound."""
        if self.clear_sound:
            self.clear_sound.play()

    def play_hard_drop(self):
        """Play hard drop sound."""
        if self.hard_drop_sound:
            self.hard_drop_sound.play()

    def toggle_music(self):
        """Toggle background music on/off."""
        self.music_enabled = not self.music_enabled
        if self.music_enabled:
            try:
                pygame.mixer.music.unpause()
            except Exception:
                pass
        else:
            try:
                pygame.mixer.music.pause()
            except Exception:
                pass

    def stop_music(self):
        """Stop background music."""
        try:
            pygame.mixer.music.stop()
        except Exception:
            pass
