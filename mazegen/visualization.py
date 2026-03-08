from typing import Optional, Set, Tuple
from .constants import Wall, Color
from .maze import Maze
from .config import MazeConfig


def display_solve(
    config: MazeConfig, solution: Optional[str]
) -> Set[Tuple[int, int]]:
    """ Trace a maze solution path and return all visited coordinates.

        Starting from the maze entry point, follows a series of
        directional moves (N/S/E/W) to determine which cells are
        visited along the solution path.

        config (MazeConfig): Configuration object containing maze
            properties, including the entry point coordinates.
        solution (Optional[str])
        : A string of directional moves
            ('N', 'S', 'E', 'W') representing the solution path.
            If None or "todo", returns only the entry point.

        Set[Tuple[int, int]]: A set of (x, y) coordinate tuples
        representing all cells visited along the solution path,
        including the entry point.
        config: MazeConfig, solution: Optional[str]
    """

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


def display_maze(
    maze: Maze, config: MazeConfig, solution: Optional[str] = None,
    msg: str = "", explored: Optional[Set[Tuple[int, int]]] = None
) -> None:
    """
    Display a maze in the terminal with colored output.

    Renders a maze grid with walls and paths, optionally showing the
    solution path and special locations (entry and exit points). The
    output uses color codes to distinguish between different elements.

    Args:
        maze (Maze): The maze object containing the grid structure
            to display.
        config (MazeConfig): Configuration object containing maze
            metadata such as entry and exit coordinates.
        solution (Optional[str]): Optional solution string representing
            the path from entry to exit. If provided, the solution path
            will be highlighted in the displayed maze. Defaults to None.

    Returns:
        None: Prints the formatted maze directly to standard output.
    """
    path_coords = display_solve(config, solution)
    output = []
    output.append(Color.MOVE_HOME)

    if explored is None:
        explored = set()

    for y, row in enumerate(maze.grid):
        top_line = ""
        mid_line = ""

        for x, cell in enumerate(row):
            top_line += Color.WALL
            if cell & Wall.NORTH:
                top_line += Color.WALL
            else:
                if (x, y) in path_coords and (x, y-1) in path_coords:
                    top_line += Color.SOLUTION
                elif (x, y) in explored and (x, y-1) in explored:
                    top_line += Color.EXPLORED
                else:
                    top_line += Color.PATH

            if cell & Wall.WEST:
                mid_line += Color.WALL
            else:
                if (x, y) in path_coords and (x-1, y) in path_coords:
                    mid_line += Color.SOLUTION
                elif (x, y) in explored and (x-1, y) in explored:
                    mid_line += Color.EXPLORED
                else:
                    mid_line += Color.PATH

            if (x, y) == config.entry:
                mid_line += Color.START
            elif (x, y) == config.eexit:
                mid_line += Color.EXIT
            elif (x, y) in path_coords:
                mid_line += Color.SOLUTION
            elif (x, y) in explored:
                mid_line += Color.EXPLORED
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
    if msg:
        output.append(f"{Color.RESET}{msg}{Color.CLEAR_LINE}\n")
    else:
        output.append(f"{Color.CLEAR_LINE}\n")
    print("".join(output))


def user_inputs(show_animation: bool, show_solution: bool) -> str:
    animation_status = "ON" if show_animation else "OFF"
    print(f"\n{Color.RESET}=== A-Maze-ing ==={Color.CLEAR_LINE}")
    print(f"1. Re-generate a new maze{Color.CLEAR_LINE}")
    print(f"2. Show/Hide path from entry to exit{Color.CLEAR_LINE}")
    print(f"3. Rotate maze colors{Color.CLEAR_LINE}")

    if show_solution:
        print(f"4. Toggle animation ({animation_status}){Color.CLEAR_LINE}")
        print(f"5. Quit{Color.CLEAR_LINE}")
        choice = input(f"Choice? (1-5): {Color.CLEAR_LINE}")
    else:
        print(f"4. Quit{Color.CLEAR_LINE}")
        choice = input(f"Choice? (1-4): {Color.CLEAR_LINE}")

    if not show_solution and choice == "4":
        return "5"  # Remap Quit to 5

    return choice
