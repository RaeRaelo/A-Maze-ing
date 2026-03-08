from .maze import Maze
from .config import MazeConfig


def save_maze(config: MazeConfig, maze: Maze, filename: str,
              solution: str) -> None:
    """Converts the rows into Hex and outputs them to the specified file"""
    with open(filename, 'w') as f:
        for row in maze.grid:
            hex_row = "".join([f"{cell:X}" for cell in row])
            # We use f string format for converion
            f.write(hex_row + "\n")
        f.write("\n")
        f.write(f"{config.entry[0]},{config.entry[1]}\n")
        f.write(f"{config.eexit[0]},{config.eexit[1]}\n")
        f.write(solution + "\n")
