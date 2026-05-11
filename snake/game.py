"""Game manager for Snake game with difficulty levels."""

import time
import curses
from typing import Dict

from snake.core import GameCore
from snake.input import InputHandler, InputEvent
from snake.renderer import Renderer


class GameManager:
    """Manages the Snake game with difficulty settings."""
    
    DIFFICULTY_SPEEDS = {
        'easy': 0.2,
        'medium': 0.1,
        'hard': 0.05,
    }
    
    def __init__(self, difficulty: str = 'medium', stdscr=None):
        if difficulty not in self.DIFFICULTY_SPEEDS:
            raise ValueError(f"Invalid difficulty: {difficulty}. Must be one of {list(self.DIFFICULTY_SPEEDS.keys())}")
        
        self.difficulty = difficulty
        self.speed = self.DIFFICULTY_SPEEDS[difficulty]
        
        self.core = GameCore()
        self.input = InputHandler()
        self.renderer = Renderer(width=self.core.width, height=self.core.height, stdscr=None)
        
        self.running = False
        self.last_update = 0.0
    
    def start(self) -> None:
        """Start the game loop."""
        self.running = True
        self.last_update = time.time()
        self.core.reset()
        
        while self.running:
            self._process_input()
            self._update_game()
            self._render()
            self._wait()
    
    def stop(self) -> None:
        """Stop the game loop."""
        self.running = False
    
    def _process_input(self) -> None:
        """Process pending input events."""
        event = self.input.get_pending()
        if not event:
            return
        
        if event == InputEvent.QUIT:
            self.running = False
        elif event == InputEvent.RESTART:
            self.core.reset()
        elif event == InputEvent.PAUSE:
            self.core.paused = not self.core.paused
        elif event in (InputEvent.UP, InputEvent.DOWN, InputEvent.LEFT, InputEvent.RIGHT):
            direction_map = {
                InputEvent.UP: 'up',
                InputEvent.DOWN: 'down',
                InputEvent.LEFT: 'left',
                InputEvent.RIGHT: 'right',
            }
            self.core.change_direction(direction_map[event])
    
    def _update_game(self) -> None:
        """Update game state."""
        if not self.core.paused and not self.core.game_over:
            current_time = time.time()
            if current_time - self.last_update >= self.speed:
                self.core.update()
                self.last_update = current_time
    
    def _render(self) -> None:
        """Render game state."""
        state = self.core.get_state()
        self.renderer.set_score(state['score'])
        if state['game_over']:
            self.renderer.set_game_over()
        self.renderer.render(state['snake'], state['food'])
    
    def _wait(self) -> None:
        """Wait for next frame."""
        if not self.core.paused and not self.core.game_over:
            time.sleep(0.01)
    
    def change_difficulty(self, difficulty: str) -> None:
        """Change game difficulty."""
        if difficulty not in self.DIFFICULTY_SPEEDS:
            raise ValueError(f"Invalid difficulty: {difficulty}")
        
        self.difficulty = difficulty
        self.speed = self.DIFFICULTY_SPEEDS[difficulty]
    
    def get_score(self) -> int:
        """Get current score."""
        return self.core.score
    
    def is_game_over(self) -> bool:
        """Check if game is over."""
        return self.core.game_over
    
    def is_paused(self) -> bool:
        """Check if game is paused."""
        return self.core.paused


def create_game(difficulty: str = 'medium') -> GameManager:
    """Factory function to create a game manager."""
    return GameManager(difficulty)
