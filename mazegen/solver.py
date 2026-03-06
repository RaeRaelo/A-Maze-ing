import os
import time
from collections import deque
from typing import Tuple, Dict, Set
from .maze import Maze
from .config import MazeConfig
from .constants import Wall, VISUALIZATION_ANIMATION_SPEED
from .visualization import display_maze


class MazeSolver:
    def __init__(self, maze: Maze, config: MazeConfig) -> None:
        self.maze = maze
        self.config = config
        self.status_msg = ""

    def solve(self, animate: bool = False) -> str:
        """
        Solves the maze using BFS (Breadth First Search).
        Returns a string of directions (e.g., "SSENE...").
        If no solution is found, returns "todo" (or raises error).
        """
        start_x, start_y = self.config.entry
        end_x, end_y = self.config.eexit

        # 1. Search Queue
        queue = deque([(start_x, start_y)])

        # 2. Parents' Dictionary
        # Key:
        #   Current cell (child)
        # Value:
        #   Where did we come from? parent, and in which direction? direction
        came_from: Dict[Tuple[int, int], Tuple[Tuple[int, int], str]] = {}

        # Put the starting point in the dictionary so we don't visit it twice
        came_from[(start_x, start_y)] = ((start_x, start_y), "")

        self.status_msg = "Searching for path (BFS)..."

        # 3. The Search Loop
        while queue:
            cx, cy = queue.popleft()  # Take the first cell in the queue

            # Have we reached the end?
            if (cx, cy) == (end_x, end_y):
                return self._reconstruct_path(came_from, (start_x, start_y),
                                              (end_x, end_y))

            # Checking neighbors
            for direction_str, dx, dy, wall_check in [
                ("N", 0, -1, Wall.NORTH),
                ("S", 0, 1, Wall.SOUTH),
                ("E", 1, 0, Wall.EAST),
                ("W", -1, 0, Wall.WEST)
            ]:
                nx, ny = cx + dx, cy + dy

                # Conditions of passage:
                # 1. The neighbor is within the boundaries
                # 2. Not been visited before (not in the "came_from" section)
                # 3. There is no wall between current cell and neighbors
                if (0 <= nx < self.config.width and
                    0 <= ny < self.config.height and
                   (nx, ny) not in came_from):

                    # Is the wall open?
                    # Check the current cell:
                    #   Does it have a wall in this direction?
                    # If the result is 0 (False):
                    #   it means there is no wall and passage is possible
                    if not (self.maze.grid[cy][cx] & wall_check):

                        # Information log:
                        #   "We arrived at (nx, ny)
                        #   coming from (cx, cy)
                        #   in the direction of direction_str"
                        queue.append((nx, ny))
                        came_from[(nx, ny)] = ((cx, cy), direction_str)

            if animate:
                self._animate_step(set(came_from.keys()))

        # If the queue empties and we haven't reached the end
        return "todo"

    def _animate_step(self, explored: Set[Tuple[int, int]]) -> None:
        os.system('clear')
        display_maze(self.maze, self.config,
                     msg=self.status_msg, explored=explored)
        time.sleep(VISUALIZATION_ANIMATION_SPEED)

    def _reconstruct_path(self, came_from: Dict, start: Tuple[int, int],
                          end: Tuple[int, int]) -> str:
        """
        It goes back from the end to the beginning using the come_from
        dictionary to form the final solution sentence.
        """
        current = end
        path = []

        # We go back step by step until we reach the starting point
        while current != start:
            # From the dictionary:
            #   we know who the "father" is (prev)
            #   and what the direction is (move)
            prev, move = came_from[current]

            # We add movement to the list
            path.append(move)

            # We move on to the father
            current = prev

        # The path is now reversed (from end to start: W, N, S...)
        # We reverse it to become true (S, N, W...)
        return "".join(path[::-1])
