"""Game core module for Snake game.

This module implements the core game logic including:
- Snake movement and growth mechanics
- Collision detection (with self and boundaries)
- Food eating and scoring
- Game state management (running, game over)
"""

from enum import Enum
from typing import List, Tuple, Optional


class Direction(Enum):
    """Possible movement directions for the snake."""
    UP = (0, -1)
    DOWN = (0, 1)
    LEFT = (-1, 0)
    RIGHT = (1, 0)

    @property
    def x(self) -> int:
        """Return the x component of the direction."""
        return self.value[0]

    @property
    def y(self) -> int:
        """Return the y component of the direction."""
        return self.value[1]


class GameCore:
    """Core game logic for the Snake game.

    Manages the snake's position, movement, growth, collision detection,
    and game state.
    """

    def __init__(self, width: int = 20, height: int = 20):
        """Initialize the game core.

        Args:
            width: Width of the game board in cells.
            height: Height of the game board in cells.
        """
        self.width = width
        self.height = height
        self.reset()

    @property
    def score(self) -> int:
        """Return the current score."""
        return self._score

    @property
    def game_over(self) -> bool:
        """Check if the game is over."""
        return self._game_over

    @property
    def paused(self) -> bool:
        """Check if the game is paused."""
        return self._paused

    @paused.setter
    def paused(self, value: bool) -> None:
        """Set pause state."""
        self._paused = value
        if value:
            self._running = False
        else:
            self._running = True

    def change_direction(self, direction: str) -> None:
        """Change snake direction using string name.
        
        Args:
            direction: One of 'up', 'down', 'left', 'right'.
        """
        dir_map = {
            'up': Direction.UP,
            'down': Direction.DOWN,
            'left': Direction.LEFT,
            'right': Direction.RIGHT,
        }
        if direction in dir_map:
            self.set_direction(dir_map[direction])

    def reset(self) -> None:
        """Reset the game to its initial state."""
        self._snake: List[Tuple[int, int]] = [(10, 10)]
        self._direction = Direction.RIGHT
        self._next_direction = Direction.RIGHT
        self._food: Optional[Tuple[int, int]] = None
        self._score = 0
        self._game_over = False
        self._running = True
        self._paused = False
        self._place_food()

    def start(self) -> None:
        """Start or resume the game."""
        self._running = True
        self._game_over = False

    def stop(self) -> None:
        """Stop the game."""
        self._running = False

    def get_snake(self) -> List[Tuple[int, int]]:
        """Return the current snake positions."""
        return self._snake.copy()

    def get_food(self) -> Optional[Tuple[int, int]]:
        """Return the current food position."""
        return self._food

    def get_score(self) -> int:
        """Return the current score."""
        return self._score

    def set_direction(self, direction: Direction) -> None:
        """Set the snake's direction.

        Prevents reversing directly into the opposite direction.

        Args:
            direction: The new direction to move.
        """
        if self._is_opposite_direction(direction):
            return
        self._next_direction = direction

    def update(self) -> None:
        """Update the game state by one tick.

        Moves the snake, checks for collisions, and handles food eating.
        """
        if not self._running or self._game_over:
            return

        self._direction = self._next_direction
        head = self._snake[0]
        new_head = (head[0] + self._direction.x, head[1] + self._direction.y)

        if self._check_collision(new_head):
            self._game_over = True
            self._running = False
            return

        self._snake.insert(0, new_head)

        if self._food and new_head == self._food:
            self._score += 1
            self._place_food()
        else:
            self._snake.pop()

    def _check_collision(self, position: Tuple[int, int]) -> bool:
        """Check if a position results in a collision.

        Args:
            position: The position to check.

        Returns:
            True if there is a collision, False otherwise.
        """
        x, y = position

        if x < 0 or x >= self.width or y < 0 or y >= self.height:
            return True

        if position in self._snake:
            return True

        return False

    def _place_food(self) -> None:
        """Place food at a random position not occupied by the snake."""
        import random

        while True:
            x = random.randint(0, self.width - 1)
            y = random.randint(0, self.height - 1)
            position = (x, y)

            if position not in self._snake:
                self._food = position
                break

    def get_state(self) -> dict:
        """Return current game state as a dictionary.
        
        Returns:
            Dictionary with snake, food, score, game_over, and paused status.
        """
        return {
            'snake': self._snake.copy(),
            'food': self._food,
            'score': self._score,
            'game_over': self._game_over,
            'paused': self._paused,
        }

    def _is_opposite_direction(self, direction: Direction) -> bool:
        """Check if the direction is opposite to the current direction.

        Args:
            direction: The direction to check.

        Returns:
            True if the direction is opposite, False otherwise.
        """
        if self._direction == Direction.UP and direction == Direction.DOWN:
            return True
        if self._direction == Direction.DOWN and direction == Direction.UP:
            return True
        if self._direction == Direction.LEFT and direction == Direction.RIGHT:
            return True
        if self._direction == Direction.RIGHT and direction == Direction.LEFT:
            return True
        return False
