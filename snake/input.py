"""Input handling for Snake game."""

import curses
from enum import Enum
from typing import Optional


class InputEvent(Enum):
    """Input events that can be processed by the game."""
    NONE = 0
    UP = 1
    DOWN = 2
    LEFT = 3
    RIGHT = 4
    QUIT = 5
    RESTART = 6
    PAUSE = 7


class InputHandler:
    """Handles player input and manages input buffering."""
    
    def __init__(self, buffer_size: int = 2):
        self.buffer: list[InputEvent] = []
        self.buffer_size = buffer_size
    
    def handle_key(self, key: int, current_direction: str) -> InputEvent:
        """Handle keyboard input and return InputEvent.
        
        Args:
            key: The key code from curses (integer).
            current_direction: The snake's current direction as string.
            
        Returns:
            The InputEvent corresponding to the key pressed.
        """
        # Arrow keys and WASD
        if key in (curses.KEY_UP, ord('w'), ord('W')):
            if current_direction != 'down':
                return InputEvent.UP
        elif key in (curses.KEY_DOWN, ord('s'), ord('S')):
            if current_direction != 'up':
                return InputEvent.DOWN
        elif key in (curses.KEY_LEFT, ord('a'), ord('A')):
            if current_direction != 'right':
                return InputEvent.LEFT
        elif key in (curses.KEY_RIGHT, ord('d'), ord('D')):
            if current_direction != 'left':
                return InputEvent.RIGHT
        elif key in (ord('q'), ord('Q')):
            return InputEvent.QUIT
        elif key in (ord('r'), ord('R')):
            return InputEvent.RESTART
        elif key in (ord('p'), ord('P'), ord(' ')):
            return InputEvent.PAUSE
        
        return InputEvent.NONE
    
    def get_pending(self) -> Optional[InputEvent]:
        """Get the next pending input event from buffer.
        
        Returns:
            The next InputEvent, or None if buffer is empty.
        """
        if self.buffer:
            return self.buffer.pop(0)
        return None
    
    def clear_buffer(self) -> None:
        """Clear all buffered events."""
        self.buffer.clear()
