import os
import time
import random
from typing import Optional, List, Tuple
from .maze import Maze
from .config import MazeConfig
from .constants import Wall, Algo, VISUALIZATION_ANIMATION_SPEED
from .visualization import display_maze


class MazeGenerator:
    def __init__(self, maze: Maze, config: MazeConfig) -> None:
        self.maze = maze
        self.config = config
        self.status_msg = ""

        # 1. Seed for reproducibility
        if config.seed is not None:
            random.seed(config.seed)

        # 2. Visited Matrix (False = Unvisited, True = Visited)
        self.visited: List[List[bool]] = [
            [False for _ in range(config.width)]
            for _ in range(config.height)
        ]

    def generate(self, animate: bool = False) -> Optional[str]:
        """
        Main generation process:
        1. Draw '42' mask. 2. Carve maze. 3. Make imperfect (optional).
        """

        warning_msg = None

        # 1. Attempt to draw "42" Mask
        if self.config.width >= 8 and self.config.height >= 6:
            self._draw_42()
        else:
            warning_msg = "Map too small for '42' pattern, The smallest "
            "suitable size is 8,6"

        start_x, start_y = self.config.entry

        # 2. Choose Algorithm
        if self.config.algorithm == Algo.PRIM:
            self.status_msg = "Starting Prim's Algorithm..."
            self._generate_prims(start_x, start_y, animate)
        else:
            self.status_msg = "Starting Recursive Backtracker from "
            f"{start_x},{start_y}..."
            self._carve_passages(start_x, start_y, animate)

        # 3. Handle 'Perfect' constraint
        if not self.config.perfect:
            self._make_imperfect()

        return warning_msg

    def _draw_42(self) -> None:
        """Draws the '42' pattern in the center using Wall.ALL."""
        logo = [
            "# # ###",
            "# #   #",
            "### ###",
            "  # #  ",
            "  # ###"
        ]
        logo_h = len(logo)
        logo_w = len(logo[0])

        start_y = (self.config.height - logo_h) // 2
        start_x = (self.config.width - logo_w) // 2

        for r, row_str in enumerate(logo):
            for c, char in enumerate(row_str):
                if char == '#':
                    x, y = start_x + c, start_y + r
                    # Ensure we don't block entry or exit
                    if ((x, y) != self.config.entry and
                       (x, y) != self.config.eexit):
                        self.visited[y][x] = True

    def _carve_passages(self, cx: int, cy: int, animate: bool = False) -> None:
        """Iterative Backtracker Algorithm (Depth-First)."""
        self.visited[cy][cx] = True
        stuck: List[Tuple[int, int]] = [(cx, cy)]
        while stuck:
            cx, cy = stuck[-1]
            directions = [
                (0, -1, Wall.NORTH, Wall.SOUTH),
                (0, 1, Wall.SOUTH, Wall.NORTH),
                (1, 0, Wall.EAST, Wall.WEST),
                (-1, 0, Wall.WEST, Wall.EAST)
            ]
            random.shuffle(directions)
            moved = False
            for dx, dy, direction, opposite in directions:
                nx, ny = cx + dx, cy + dy

                if (0 <= nx < self.config.width and
                        0 <= ny < self.config.height and
                        not self.visited[ny][nx]):

                    # Carve walls
                    self.maze.grid[cy][cx] &= ~direction
                    self.maze.grid[ny][nx] &= ~opposite

                    if animate:
                        self._animate_step()

                    self.visited[ny][nx] = True
                    stuck.append((nx, ny))
                    moved = True
                    break

            if not moved:
                stuck.pop()

    def _generate_prims(self, start_x: int, start_y: int,
                        animate: bool = False) -> None:
        """Prim's Algorithm (Randomized MST)."""
        frontier: List[Tuple[int, int]] = []
        self.visited[start_y][start_x] = True

        # Initial neighbors
        for dx, dy in [(0, -1), (0, 1), (1, 0), (-1, 0)]:
            nx, ny = start_x + dx, start_y + dy
            if (0 <= nx < self.config.width and
                    0 <= ny < self.config.height and
                    not self.visited[ny][nx]):
                frontier.append((nx, ny))

        print("Starting Prim's Algorithm...")

        while frontier:
            # Pick random cell from frontier
            idx = random.randint(0, len(frontier) - 1)
            cx, cy = frontier.pop(idx)

            if self.visited[cy][cx]:
                continue

            # Find valid neighbors to connect to
            neighbors = []
            directions = [
                (0, -1, Wall.NORTH, Wall.SOUTH),
                (0, 1, Wall.SOUTH, Wall.NORTH),
                (1, 0, Wall.EAST, Wall.WEST),
                (-1, 0, Wall.WEST, Wall.EAST)
            ]

            for dx, dy, wall, opp in directions:
                nx, ny = cx + dx, cy + dy
                if (0 <= nx < self.config.width and
                        0 <= ny < self.config.height and
                        self.visited[ny][nx]):

                    # Connect only to start point
                    # or non-solid walls (respect 42)
                    if ((nx, ny) == (start_x, start_y) or
                            self.maze.grid[ny][nx] != Wall.ALL):
                        neighbors.append((wall, opp, nx, ny))

            if neighbors:
                wall, opp, nx_n, ny_n = random.choice(neighbors)

                # Connect
                self.maze.grid[cy][cx] &= ~wall
                self.maze.grid[ny_n][nx_n] &= ~opp
                self.visited[cy][cx] = True

                if animate:
                    self._animate_step()

                # Add new neighbors to frontier
                for dx, dy, _, _ in directions:
                    nx, ny = cx + dx, cy + dy
                    if (0 <= nx < self.config.width and
                            0 <= ny < self.config.height and
                            not self.visited[ny][nx]):
                        frontier.append((nx, ny))

    def _make_imperfect(self) -> None:
        """Removes random walls to create loops (approx 5%)."""
        self.status_msg = "Making maze imperfect (creating loops)..."
        count = 0
        limit = (self.config.width * self.config.height) // 20

        while count < limit:
            cx = random.randint(1, self.config.width - 2)
            cy = random.randint(1, self.config.height - 2)

            directions = [
                (0, -1, Wall.NORTH, Wall.SOUTH),
                (0, 1, Wall.SOUTH, Wall.NORTH),
                (1, 0, Wall.EAST, Wall.WEST),
                (-1, 0, Wall.WEST, Wall.EAST)
            ]
            dx, dy, wall, opp = random.choice(directions)
            nx, ny = cx + dx, cy + dy

            # Break wall ONLY if it exists
            # AND neither cell is part of 42 (Wall.ALL)
            if (self.maze.grid[cy][cx] != Wall.ALL and
                    self.maze.grid[ny][nx] != Wall.ALL and
                    (self.maze.grid[cy][cx] & wall)):

                self.maze.grid[cy][cx] &= ~wall
                self.maze.grid[ny][nx] &= ~opp
                count += 1

    def _animate_step(self) -> None:
        """Helper to handle animation frame update."""
        os.system('clear')
        display_maze(self.maze, self.config, msg=self.status_msg)
        time.sleep(VISUALIZATION_ANIMATION_SPEED)
