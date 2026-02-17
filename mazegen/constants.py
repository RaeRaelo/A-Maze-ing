from enum import IntFlag
from enum import Enum


class Wall(IntFlag):
    """
    Bitmask constants for maze walls.
    Allows combining walls using bitwise OR (|).
    """
    EMPTY = 0
    NORTH = 1  # 2^0    ↑
    EAST = 2  # 2^1     →
    SOUTH = 4  # 2^2    ↓
    WEST = 8  # 2^3     ←

    # Represents a cell with all walls closed (Initial state)
    ALL = NORTH | EAST | SOUTH | WEST

    # Helpful dictionaries (will be very useful to us in the algorithm)

    # To reverse the direction :
    #   (for example: if I moved north, I entered the new cell from the south).
    @property
    def opposite(self) -> 'Wall':
        if self == Wall.NORTH:
            return Wall.SOUTH
        if self == Wall.SOUTH:
            return Wall.NORTH
        if self == Wall.EAST:
            return Wall.WEST
        if self == Wall.WEST:
            return Wall.EAST
        return Wall.EMPTY


class Color:
    RESET = "\033[0m"

    # Foreground Colors (Text)
    RED_FG = "\033[31m"
    GREEN_FG = "\033[32m"

    # Background Colors (The Blocks)
    # 40=Black, 41=Red, 42=Green, 44=Blue, 47=White
    # We use "  " (double space) with a background color to make a square block
    WALL: str = "\033[47m  \033[0m"      # White Block
    PATH: str = "\033[40m  \033[0m"      # Empty Block
    START = "\033[42m  \033[0m"     # Green Block
    EXIT = "\033[41m  \033[0m"      # Red Block
    SOLUTION = "\033[44m  \033[0m"  # Blue Block
    LOGO: str = "\033[100m  \033[0m"     # Bright Black Block
    # Cursor Movement (For animation)
    MOVE_HOME = "\033[H"
    # Eraser for extra text
    CLEAR_LINE = "\033[K"


THEMES = [
    # Theme 0: Classic (White Walls, Gray Logo)
    {
        "name": "Classic",
        "WALL": "\033[47m  \033[0m",      # White
        "PATH": "\033[40m  \033[0m",      # Black
        "LOGO": "\033[100m  \033[0m"      # Dark Gray
    },
    # Theme 1: The Matrix (Green Walls, Dark Green Logo)
    {
        "name": "Matrix",
        "WALL": "\033[42m  \033[0m",      # Green
        "PATH": "\033[40m  \033[0m",      # Black
        "LOGO": "\033[102m  \033[0m"      # Bright Green
    },
    # Theme 2: Inferno (Red Walls, Yellow Path)
    {
        "name": "Inferno",
        "WALL": "\033[41m  \033[0m",      # Red
        "PATH": "\033[43m  \033[0m",      # Yellow
        "LOGO": "\033[101m  \033[0m"      # Bright Red
    },
    # Theme 3: Ocean (Blue Walls, Cyan Path)
    {
        "name": "Ocean",
        "WALL": "\033[44m  \033[0m",      # Blue
        "PATH": "\033[46m  \033[0m",      # Cyan
        "LOGO": "\033[104m  \033[0m"      # Bright Blue
    }
]

_current_theme_idx = 0


def cycle_colors():
    """Cycles to the next color theme and updates the Color class."""
    global _current_theme_idx

    # 1. Move to next index (loop back to 0 if at end)
    _current_theme_idx = (_current_theme_idx + 1) % len(THEMES)
    theme = THEMES[_current_theme_idx]

    # 2. Update the Color class attributes directly
    Color.WALL = theme["WALL"]
    Color.PATH = theme["PATH"]
    Color.LOGO = theme["LOGO"]

    return theme["name"]


class Algo(str, Enum):
    """
    Supported generation algorithms.
    Used for the Bonus part (Multiple Algorithms).
    """
    RECURSIVE = "recursive"  # The main one (Recursive Backtracker)
    PRIM = "prim"           # Bonus

# Understood as well all needed for me to understand is the algos!
