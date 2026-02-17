from .constants import Wall, Color
from .maze import Maze
from .config import MazeConfig


def display_solve(config: MazeConfig, solution: str) -> set[tuple[int, int]]:
    # Starting at entry point
    cx, cy = config.entry

    # Creating a set to store all the visited cells
    path_coords = set()
    path_coords.add((cx, cy))

    if not solution or solution == "todo":
        return path_coords

    # Mapping letters to coordinate changes
    moves = {
        'N': (0, -1),
        'S': (0, 1),
        'E': (1, 0),
        'W': (-1, 0)
    }

    # Looping through every letter in the solution string
    for move in solution:
        if move in moves:
            dx, dy = moves[move]
            cx += dx
            cy += dy
            path_coords.add((cx, cy))

    return path_coords


def display_maze(maze: Maze, config: MazeConfig = None, solution: str = None):
    path_coords = display_solve(config, solution)
    output = []
    output.append(Color.MOVE_HOME)

    for y, row in enumerate(maze.grid):
        top_line = ""
        mid_line = ""

        for x, cell in enumerate(row):
            top_line += Color.WALL
            if cell & Wall.NORTH:
                top_line += Color.WALL
            else:
                top_line += Color.PATH

            if cell & Wall.WEST:
                mid_line += Color.WALL
            else:
                mid_line += Color.PATH

            if (x, y) == config.entry:
                mid_line += Color.START
            elif (x, y) == config.eexit:
                mid_line += Color.EXIT
            elif (x, y) in path_coords:
                mid_line += Color.SOLUTION
            elif cell == Wall.ALL:
                mid_line += Color.LOGO
            else:
                mid_line += Color.PATH

        top_line += Color.WALL
        if row[-1] & Wall.EAST:
            mid_line += Color.WALL
        else:
            mid_line += Color.PATH

        output.append(top_line + "\n")
        output.append(mid_line + "\n")

    bottom_line = ""
    for cell in maze.grid[-1]:
        bottom_line += Color.WALL
        if cell & Wall.SOUTH:
            bottom_line += Color.WALL
        else:
            bottom_line += Color.PATH
    bottom_line += Color.WALL
    output.append(bottom_line + "\n")
    print("".join(output))


def user_inputs():
    print(f"\n{Color.RESET}=== A-Maze-ing ==={Color.CLEAR_LINE}")
    print(f"1. Re-generate a new maze{Color.CLEAR_LINE}")
    print(f"2. Show/Hide path from entry to exit{Color.CLEAR_LINE}")
    print(f"3. Rotate maze colors{Color.CLEAR_LINE}")
    print(f"4. Quit{Color.CLEAR_LINE}")
    print(f"{Color.CLEAR_LINE}", end="")
    return (input("Choice? (1-4): "))
