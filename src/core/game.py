#game.py
from src.core.grid import Grid
from src.core.blocks import *
from src.ui.audio import AudioManager
import random
import pygame


class Game:
    def __init__(self, music_on=True, score_multiplier=1.0):
        self.grid = Grid()
        self.blocks = [IBlock(), JBlock(), LBlock(), OBlock(), SBlock(), TBlock(), ZBlock()]
        self.current_block = self.get_random_block()
        self.next_block = self.get_random_block()
        self.game_over = False
        self.score = 0
        self.score_multiplier = score_multiplier

        # Initialize audio manager
        self.audio = AudioManager(music_enabled=music_on)

    def update_score(self, lines_cleared, move_down_points):
        if lines_cleared == 1:
            self.score += int(100 * self.score_multiplier)
        elif lines_cleared == 2:
            self.score += int(300 * self.score_multiplier)
        elif lines_cleared == 3:
            self.score += int(500 * self.score_multiplier)
        self.score += move_down_points

    def get_random_block(self):
        if len(self.blocks) == 0:
            self.blocks = [IBlock(), JBlock(), LBlock(), OBlock(), SBlock(), TBlock(), ZBlock()]
        block = random.choice(self.blocks)
        self.blocks.remove(block)
        # ensure block starts at default spawn position (blocks should set their own x/y)
        return block

    def move_left(self):
        self.current_block.move(0, -1)
        if not self.block_inside() or not self.block_fits():
            self.current_block.move(0, 1)

    def move_right(self):
        self.current_block.move(0, 1)
        if not self.block_inside() or not self.block_fits():
            self.current_block.move(0, -1)

    def move_down(self):
        # try move down; if can't → lock
        self.current_block.move(1, 0)
        if not self.block_inside() or not self.block_fits():
            # undo move
            self.current_block.move(-1, 0)
            self.lock_block()

    def hard_drop(self):
        """Rơi tức thì (SPACE) — +2 điểm cho mỗi ô rơi"""
        distance = 0
        while True:
            self.current_block.move(1, 0)
            if not self.block_inside() or not self.block_fits():
                self.current_block.move(-1, 0)
                break
            distance += 1

        if distance > 0:
            self.audio.play_hard_drop()
            self.update_score(0, distance * 2)

        self.lock_block()

    def lock_block(self):
        """
        Ghi block hiện tại vào lưới. 
        Chỉ ghi các ô có row >= 0 để tránh index âm (spawn above top).
        Sau khi lock, spawn next block. Nếu new block va chạm (không fit) -> game over.
        """
        tiles = self.current_block.get_cell_positions()
        for position in tiles:
            # only write into grid when the tile is inside visible area
            if position.row >= 0 and 0 <= position.column < self.grid.width and position.row < self.grid.height:
                self.grid.grid[position.row][position.column] = self.current_block.id

        # Clear full rows and update score
        rows_cleared = self.grid.clear_full_rows()
        if rows_cleared > 0:
            self.audio.play_clear()
            self.update_score(rows_cleared, 0)

        # Spawn next block AFTER clearing lines
        self.current_block = self.next_block
        self.next_block = self.get_random_block()

        # If the newly spawned current_block overlaps existing fixed tiles (inside visible area),
        # then the game really is over.
        if not self.block_fits():
            self.game_over = True

    def reset(self):
        # Reset everything to start a fresh game
        self.grid.reset()
        self.blocks = [IBlock(), JBlock(), LBlock(), OBlock(), SBlock(), TBlock(), ZBlock()]
        self.current_block = self.get_random_block()
        self.next_block = self.get_random_block()
        self.score = 0
        self.game_over = False

    def block_fits(self):
        """
        Return True if current_block's occupied cells do not collide with fixed cells on the grid.
        Important: cells with row < 0 (above visible area) are considered 'fitting' (not a collision).
        """
        for tile in self.current_block.get_cell_positions():
            # ignore tiles above the visible area (row < 0)
            if tile.row < 0:
                continue
            # columns outside [0, width-1] or rows beyond bottom are invalid (should be caught by block_inside)
            if not (0 <= tile.column < self.grid.width and 0 <= tile.row < self.grid.height):
                return False
            if not self.grid.is_empty(tile.row, tile.column):
                return False
        return True

    def rotate(self):
        self.current_block.rotate()
        if not self.block_inside() or not self.block_fits():
            self.current_block.undo_rotation()
        else:
            self.audio.play_rotate()

    def block_inside(self):
        """
        Check boundaries: allow tiles with row < 0 (spawn area above top).
        Return False if any tile is outside left/right bounds or below bottom.
        """
        for tile in self.current_block.get_cell_positions():
            # allow tile above the top
            if tile.row < 0:
                # still must check column is valid
                if not (0 <= tile.column < self.grid.width):
                    return False
                continue
            # tile is within visible area -> fully check inside
            if not self.grid.is_inside(tile.row, tile.column):
                return False
        return True

    def draw(self, screen):
        self.grid.draw(screen)
        self.current_block.draw(screen, 11, 11)

        if self.next_block.id == 3:
            self.next_block.draw(screen, 255, 290)
        elif self.next_block.id == 4:
            self.next_block.draw(screen, 255, 280)
        else:
            self.next_block.draw(screen, 270, 270)

