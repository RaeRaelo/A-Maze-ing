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
    START: str = "\033[42m  \033[0m"
    EXIT: str = "\033[41m  \033[0m"      # Red Block
    # Background Colors (The Blocks)
    # 40=Black, 41=Red, 42=Green, 44=Blue, 47=White
    # We use "  " (double space) with a background color to make a square block
    WALL: str = "\033[47m  \033[0m"
    PATH: str = "\033[40m  \033[0m"
    LOGO: str = "\033[100m  \033[0m"
    SOLUTION: str = "\033[44m  \033[0m"
    EXPLORED: str = "\033[43m  \033[0m"
    # Cursor Movement (For animation)
    MOVE_HOME = "\033[H"
    # Eraser for extra text
    CLEAR_LINE = "\033[K"


THEMES = [
    {
        "name": "Classic",
        "WALL": "\033[47m  \033[0m",      # White
        "PATH": "\033[40m  \033[0m",      # Black
        "LOGO": "\033[100m  \033[0m",     # Gray
        "SOLUTION": "\033[44m  \033[0m",  # Blue
        "EXPLORED": "\033[43m  \033[0m",  # Yellow
        "START": "\033[42m  \033[0m",     # Green
        "EXIT": "\033[41m  \033[0m"       # Red
    },
    {
        "name": "Matrix",
        "WALL": "\033[42m  \033[0m",       # Green
        "PATH": "\033[40m  \033[0m",       # Black
        "LOGO": "\033[32m  \033[0m",       # Dark Green
        "SOLUTION": "\033[102m  \033[0m",  # Neon Green
        "EXPLORED": "\033[100m  \033[0m",  # Faded Gray
        "START": "\033[47m  \033[0m",      # White
        "EXIT": "\033[41m  \033[0m"       # Bright Neon
    },
    {
        "name": "Inferno",
        "WALL": "\033[41m  \033[0m",      # Red
        "PATH": "\033[43m  \033[0m",      # Yellow
        "LOGO": "\033[101m  \033[0m",     # Bright Red
        "SOLUTION": "\033[45m  \033[0m",  # Purple
        "EXPLORED": "\033[41m░░\033[0m",   # Red Tint
        "START": "\033[103m  \033[0m",    # Bright Yellow
        "EXIT": "\033[40m  \033[0m"       # Black (Charred)
    },
    {
        "name": "Ocean",
        "WALL": "\033[44m  \033[0m",      # Blue
        "PATH": "\033[46m  \033[0m",      # Cyan
        "LOGO": "\033[104m  \033[0m",     # Bright Blue
        "SOLUTION": "\033[47m  \033[0m",  # White
        "EXPLORED": "\033[104m░░\033[0m",  # Light Blue Pulse
        "START": "\033[45m  \033[0m",    # Bright Cyan
        "EXIT": "\033[209m  \033[0m"       # Deep Blue
    },
    {
        "name": "Synthwave",
        "WALL": "\033[45m  \033[0m",       # Magenta
        "PATH": "\033[44m  \033[0m",       # Blue
        "LOGO": "\033[105m  \033[0m",      # Bright Pink
        "SOLUTION": "\033[106m  \033[0m",  # Cyan
        "EXPLORED": "\033[40m░░\033[0m",   # Dark
        "START": "\033[214m  \033[0m",     # Neon Pink
        "EXIT": "\033[104m  \033[0m"       # Neon Blue
    },
    {
        "name": "Midnight",
        "WALL": "\033[100m  \033[0m",     # Gray
        "PATH": "\033[40m  \033[0m",      # Black
        "LOGO": "\033[40m░░\033[0m",      # Shadow
        "SOLUTION": "\033[47m  \033[0m",  # White
        "EXPLORED": "\033[40m  \033[0m",  # Pure Black
        "START": "\033[107m  \033[0m",    # Bright White
        "EXIT": "\033[31m  \033[0m"       # Dim Red
    }
]

# Speed of the animation (lower is faster)
VISUALIZATION_ANIMATION_SPEED = 0.03

_current_theme_idx = 0


def cycle_colors() -> str:
    """Cycles to the next color theme and updates the Color class."""
    global _current_theme_idx

    # 1. Move to next index (loop back to 0 if at end)
    _current_theme_idx = (_current_theme_idx + 1) % len(THEMES)
    theme = THEMES[_current_theme_idx]

    # 2. Update the Color class attributes directly
    Color.WALL = theme["WALL"]
    Color.PATH = theme["PATH"]
    Color.LOGO = theme["LOGO"]
    Color.SOLUTION = theme.get("SOLUTION", "\033[44m  \033[0m")
    Color.EXPLORED = theme.get("EXPLORED", "\033[43m  \033[0m")
    Color.START = theme.get("START", "\033[42m  \033[0m")
    Color.EXIT = theme.get("EXIT", "\033[41m  \033[0m")
    return theme["name"]


class Algo(str, Enum):
    """
    Supported generation algorithms.
    Used for the Bonus part (Multiple Algorithms).
    """
    RECURSIVE = "recursive"  # The main one (Recursive Backtracker)
    PRIM = "prim"           # Bonus

# Understood as well all needed for me to understand is the algos!
