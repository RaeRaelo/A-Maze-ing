import os
from typing import Optional, Dict, Tuple, Set
from .constants import Algo
from dataclasses import dataclass


@dataclass
class MazeConfig:
    """
    Holds the maze settings.
    frozen=True makes it read-only (cannot be changed).
    """
    width: int
    height: int
    perfect: bool = False
    entry: Tuple[int, int] = (0, 0)
    eexit: Tuple[int, int] = (0, 0)  # 'exit' is a reserved keyword
    output_file: str = "output_maze.txt"
    seed: Optional[int] = None
    algorithm: str = Algo.RECURSIVE
    animate: bool = True


def _parse_bool(value: str) -> bool:
    """Converts string to boolean (True/False)."""
    value = value.lower().strip()
    if value == 'true':
        return True
    if value == 'false':
        return False
    raise ValueError(f"Invalid boolean: '{value}'. Expected True or False.")


def _parse_coords(value: str) -> Tuple[int, int]:
    """Parses 'x,y' string into a tuple (x, y)."""
    try:
        parts = value.split(',')
        if len(parts) != 2:
            raise ValueError
        x = int(parts[0].strip())
        y = int(parts[1].strip())
        return (x, y)
    except ValueError:
        raise ValueError(f"Invalid coordinates: '{value}'. "
                         "Expected format 'x,y'")


def load_config(file_path: str) -> MazeConfig:
    """
    Reads config file and returns a validated MazeConfig object.
    """
    # 1. Check if file exists
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"Config file not found: {file_path}")

    raw_data: Dict[str, str] = {}
    required_keys: Set[str] = {
        'WIDTH', 'HEIGHT', 'ENTRY', 'EXIT', 'OUTPUT_FILE', 'PERFECT'
    }

    # 2. Read and parse file
    try:
        with open(file_path, 'r') as f:
            for line_num, line in enumerate(f, 1):
                line = line.strip()
                # Ignore comments and empty lines
                if not line or line.startswith('#'):
                    continue

                # Check format KEY=VALUE
                if '=' not in line:
                    raise ValueError(f"Syntax error at line {line_num}: "
                                     "Missing '='")

                key, value = line.split('=', 1)
                raw_data[key.strip()] = value.strip()

    except Exception as e:
        raise ValueError(f"Error reading file: {e}")

    # 3. Check for missing keys
    missing_keys = required_keys - raw_data.keys()
    if missing_keys:
        raise ValueError(f"Missing mandatory keys: {', '.join(missing_keys)}")

    # 4. Validate data types and logic
    width = int(raw_data['WIDTH'])
    height = int(raw_data['HEIGHT'])

    # Check min size
    if width < 3 or height < 3:
        raise ValueError(f"Maze size {width}x{height} too small.")

    entry = _parse_coords(raw_data['ENTRY'])
    exit_point = _parse_coords(raw_data['EXIT'])
    perfect = _parse_bool(raw_data['PERFECT'])
    output_file = raw_data['OUTPUT_FILE']
    forbidden_files = ['makefile', 'config.txt', 'requirements.txt']
    if output_file.lower() in forbidden_files or output_file.endswith('.py'):
        raise ValueError("Security Error: Cannot overwrite critical project "
                         f"file '{output_file}'. Please choose a different "
                         "OUTPUT_FILE.")
    seed_val = raw_data.get('SEED', '').strip()
    seed = int(seed_val) if seed_val else None
    algo_val = raw_data.get('ALGORITHM', 'recursive').strip().lower()
    animate_val = raw_data.get('ANIMATE', 'true')
    animate = _parse_bool(animate_val)

    if algo_val not in [a.value for a in Algo]:
        raise ValueError(f"Unknown algorithm: {algo_val}. Supported: "
                         f"{list(Algo)}")
    algorithm = algo_val

    # Check if Entry/Exit are inside bounds
    if not (0 <= entry[0] < width and 0 <= entry[1] < height):
        raise ValueError(f"Entry {entry} is outside maze bounds.")

    if not (0 <= exit_point[0] < width and 0 <= exit_point[1] < height):
        raise ValueError(f"Exit {exit_point} is outside maze bounds.")

    # Check that Entry is not Exit
    if entry == exit_point:
        raise ValueError(f"Entry and Exit cannot be the same: {entry}")

    return MazeConfig(
        width=width,
        height=height,
        entry=entry,
        eexit=exit_point,  # Mapping local variable to class attribute
        output_file=output_file,
        perfect=perfect,
        seed=seed,
        algorithm=algorithm,
        animate=animate
    )

# So far everything's understood except the if not blocks in load_config().
# good start so far and very clear code!
