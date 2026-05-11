# Renderer Module Design Document

## Overview
The renderer module is responsible for all visual output of the Snake game. It uses the curses library to render the game board, snake, food, score, and game over screen.

## Architecture

### Renderer Class
The main `Renderer` class encapsulates all rendering functionality.

#### Constructor
- `__init__(stdscr, width, height)`: Initializes the renderer with the curses screen object and board dimensions

#### Core Methods
- `render(snake_body, food_pos)`: Main render loop that draws all game elements
- `draw_board()`: Renders the game board grid with borders
- `draw_snake(snake_body)`: Renders the snake body with head and body segments
- `draw_food(food_pos)`: Renders the food item
- `draw_score()`: Renders the current score at the top of the screen
- `draw_game_over()`: Renders the game over screen with final score and restart instructions

#### State Management
- `set_score(score)`: Updates the current score
- `set_game_over()`: Marks the game as over
- `get_input()`: Retrieves keyboard input
- `clear()`: Clears the screen

## Rendering Details

### Board Grid System
- Board is rendered with a border using ASCII characters
- Each cell is 2 characters wide to maintain aspect ratio
- Grid coordinates are offset to allow padding around the board

### Color Palette
- Green: Snake body (pair 1)
- Red: Food (pair 2)
- Yellow: Score display (pair 3)
- White: UI text (pair 4)

### Coordinate System
- Game board starts at (2, 2) on the screen
- Snake and food positions are translated to screen coordinates
- Head is rendered as 'O', body segments as 'o'

## Dependencies
- Uses curses library for terminal rendering
- Expects snake body as list of (x, y) tuples
- Expects food position as (x, y) tuple

## Integration Points
- Called by the game manager in the main game loop
- Receives game state from core module
- Sends input back to input handler
