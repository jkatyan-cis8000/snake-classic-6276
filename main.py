#!/usr/bin/env python3
"""Main entry point for Snake game."""

import sys
import curses
from snake.game import create_game


def main():
    """Run the Snake game."""
    difficulty = 'medium'
    if len(sys.argv) > 1:
        difficulty = sys.argv[1]
    
    if difficulty not in ['easy', 'medium', 'hard']:
        print(f"Invalid difficulty: {difficulty}. Use: easy, medium, hard")
        sys.exit(1)
    
    game = create_game(difficulty)
    
    def run_game(stdscr):
        game.start(stdscr)
    
    try:
        curses.wrapper(run_game)
    except KeyboardInterrupt:
        pass


if __name__ == '__main__':
    main()
