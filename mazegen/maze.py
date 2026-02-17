from typing import List
from .constants import Wall


class Maze:
    def __init__(self, width: int, height: int) -> None:
        self.width = width
        self.height = height
        # Creating a walled network (ALL)
        self.grid: List[List[int]] = [
            [Wall.ALL for _ in range(width)]
            for _ in range(height)
        ]

    def get_cell(self, x: int, y: int) -> int:
        if 0 <= x < self.width and 0 <= y < self.height:
            # return [y] first because we need to access the line first
            return self.grid[y][x]
        raise IndexError(f"Cell ({x}, {y}) out of bounds.")

    def set_cell(self, x: int, y: int, value: int) -> None:
        if 0 <= x < self.width and 0 <= y < self.height:
            self.grid[y][x] = value
        else:
            raise IndexError(f"Cell ({x}, {y}) out of bounds.")
