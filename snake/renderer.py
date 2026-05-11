import curses
from typing import List, Tuple


class Renderer:
    def __init__(self, width: int, height: int, stdscr=None):
        self.stdscr = stdscr
        self.width = width
        self.height = height
        self.score = 0
        self.game_over = False
        if stdscr is not None:
            self._init_colors()
            self._init_curses()

    def _init_curses(self):
        curses.curs_set(0)
        self.stdscr.nodelay(True)
        self.stdscr.timeout(100)

    def _check_stdscr(self):
        if self.stdscr is None:
            raise RuntimeError("Renderer not initialized with stdscr")

    def _init_colors(self):
        curses.start_color()
        curses.use_default_colors()
        curses.init_pair(1, curses.COLOR_GREEN, -1)
        curses.init_pair(2, curses.COLOR_RED, -1)
        curses.init_pair(3, curses.COLOR_YELLOW, -1)
        curses.init_pair(4, curses.COLOR_WHITE, -1)

    def draw_board(self):
        self.stdscr.clear()
        board_top = 2
        board_left = 2
        board_width = self.width * 2 + 3
        board_height = self.height + 2

        for x in range(board_left - 1, board_left + board_width):
            self.stdscr.addch(board_top - 1, x, '-')
            self.stdscr.addch(board_top + board_height - 1, x, '-')

        for y in range(board_top, board_top + board_height - 1):
            self.stdscr.addch(y, board_left - 1, '|')
            self.stdscr.addch(y, board_left + board_width - 2, '|')

    def draw_snake(self, snake_body: List[Tuple[int, int]]):
        for i, (x, y) in enumerate(snake_body):
            if i == 0:
                self.stdscr.addch(y + 2, x * 2 + 2, 'O', curses.color_pair(1))
            else:
                self.stdscr.addch(y + 2, x * 2 + 2, 'o', curses.color_pair(1))

    def draw_food(self, food_pos: Tuple[int, int]):
        x, y = food_pos
        self.stdscr.addch(y + 2, x * 2 + 2, 'X', curses.color_pair(2))

    def draw_score(self):
        score_y = 0
        self.stdscr.addstr(score_y, 2, f'Score: {self.score}', curses.color_pair(3))

    def draw_game_over(self):
        center_y = self.height // 2
        center_x = self.width // 2

        game_over_text = 'GAME OVER'
        score_text = f'Final Score: {self.score}'
        restart_text = 'Press R to restart or Q to quit'

        self.stdscr.addstr(center_y - 1, (self.width * 2) - len(game_over_text) // 2 + 2, 
                          game_over_text, curses.color_pair(2))
        self.stdscr.addstr(center_y + 1, (self.width * 2) - len(score_text) // 2 + 2,
                          score_text, curses.color_pair(4))
        self.stdscr.addstr(center_y + 3, (self.width * 2) - len(restart_text) // 2 + 2,
                          restart_text, curses.color_pair(4))

    def render(self, snake_body: List[Tuple[int, int]], food_pos: Tuple[int, int]):
        self.draw_board()
        self.draw_snake(snake_body)
        self.draw_food(food_pos)
        self.draw_score()

        if self.game_over:
            self.draw_game_over()

        self.stdscr.refresh()

    def set_score(self, score: int):
        self.score = score

    def set_game_over(self):
        self.game_over = True

    def get_input(self):
        try:
            return self.stdscr.getch()
        except:
            return -1

    def clear(self):
        self.stdscr.clear()
