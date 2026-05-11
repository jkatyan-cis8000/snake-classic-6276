# Input Handler Module Design

## Overview
The input handler module (`snake/input.py`) manages keyboard input for directional control of the snake in the classic Snake game.

## Requirements

### Input Methods
- **Arrow Keys**: Up, Down, Left, Right
- **WASD Keys**: W (Up), S (Down), A (Left), D (Right)

### Input Buffering
- Implement a buffer to queue input commands
- Prevents rapid key presses from causing the snake to collide with itself
- Buffer size: 2 commands maximum

### Direction Rules
- Prevent 180-degree turns (e.g., cannot go directly from UP to DOWN)
- Validate direction changes before applying to game state
- Handle simultaneous key presses gracefully

### Integration
- Interface with game state to retrieve current direction
- Provide clean API for the game loop to poll inputs

## Module Structure

### Classes

#### InputHandler
Main class for handling keyboard input.

**Methods:**
- `__init__()` - Initialize input handler and buffer
- `handle_key(key)` - Process a key press event
- `get_next_direction(current_direction)` - Get buffered direction change
- `clear_buffer()` - Clear the input buffer
- `is_reverse_direction(new_dir, current_dir)` - Check if direction is 180-degree turn

### Constants
- `DIRECTIONS` - Valid direction mappings
- `BUFFER_SIZE` - Maximum buffer capacity (default: 2)

## Implementation Details

### Direction Representation
Use a simple enum or string constants for directions:
- "UP", "DOWN", "LEFT", "RIGHT"

### Input Flow
1. Game loop calls `handle_key(key)` on key events
2. Key is validated and added to buffer if not reverse direction
3. Game loop calls `get_next_direction()` to retrieve next move
4. Buffer is checked and oldest command is returned
5. Buffer size is monitored to prevent overflow

### Edge Cases
- Empty buffer returns current direction
- Multiple rapid presses queue correctly
- Reverse direction attempts are ignored
- Same direction repeated doesn't cause issues
