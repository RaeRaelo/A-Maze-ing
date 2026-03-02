*This project has been created as part of the 42 curriculum by aryahi, adahadda.*

# A-Maze-ing

## Description
**Goal:** The primary goal of this project is to develop a robust maze generator and solver that outputs results both to a file and visually in the terminal.
**Overview:** A-Maze-ing is a Python-based application that leverages graph theory to carve intricate mazes. It supports generating "perfect" (loop-free) and "imperfect" mazes, solving them efficiently, and rendering the entire process using stylised ANSI terminal graphics. The project is built with clean architecture, separating core logic from visual representation.

## Instructions
### Prerequisites
* Python 3.10 or higher
* Unix-based OS (Linux/macOS)

### Installation & Execution
This project uses a `Makefile` to automate the creation of a virtual environment and the installation of dependencies.

1. Clone the repository and navigate to the directory:
```bash
git clone <repository_url> a-maze-ing
cd a-maze-ing
```

2. Install the project (creates `.venv` and installs dependencies):
```bash
make install
```

3. Run the generator with the configuration file:
```bash
make run
```
*(Alternatively: `python3 -m mazegen.a_maze_ing config.txt`)*

### Packaging
To build the distributable Python package (`.tar.gz` and `.whl`):
```bash
make package
```

## Configuration File Format
The program relies on a configuration file (e.g., `config.txt`) formatted as `KEY=VALUE` pairs. The complete structure requires the following keys:
* `WIDTH`: The width of the maze (integer >= 3).
* `HEIGHT`: The height of the maze (integer >= 3).
* `ENTRY`: The starting coordinate formatted as `x,y`.
* `EXIT`: The ending coordinate formatted as `x,y`.
* `OUTPUT_FILE`: The path/name of the file where the maze data will be saved.
* `PERFECT`: Boolean (`true` or `false`). `true` guarantees a single path between points, `false` adds random loops.

**Bonus/Custom Keys implemented:**
* `ALGORITHM`: `recursive` (default) or `prim`.
* `ANIMATE`: `true` or `false` to enable/disable visual terminal animations.
* `SEED`: Integer for reproducible random generation.

**Example:**
```ini
WIDTH=20
HEIGHT=15
ENTRY=0,0
EXIT=19,14
OUTPUT_FILE=output.txt
PERFECT=true
ALGORITHM=recursive
ANIMATE=true
```

## Maze Generation Algorithm
### Chosen Algorithm
We chose the **Recursive Backtracker** (Depth-First Search) as our primary generation algorithm. 

### Why this algorithm?
We chose the Recursive Backtracker because it perfectly satisfies the requirement for a "Perfect Maze." It naturally creates long, winding, and complex corridors that are visually appealing and challenging to solve. From a technical standpoint, it is highly efficient to implement using a stack (or recursion) combined with bitmasking for walls, making the generation process extremely fast even for large grids.

## Code Reusability
### What is reusable and how?
The entire core logic of the project is highly reusable. We decoupled the logic from the visual terminal output by structuring the project as a standard Python package (`mazegen`).

**How to use the module in your own project:**
After installing the package via `pip` or `setup.py`, you can import and use the classes as follows:

```python
from mazegen.maze import Maze
from mazegen.generator import MazeGenerator
from mazegen.solver import MazeSolver
from mazegen.config import MazeConfig

# 1. Pass custom parameters (e.g., size and seed)
# Setting up a 20x20 maze with a specific seed for reproducibility
config = MazeConfig(width=20, height=20, entry=(0,0), eexit=(19,19), seed=42)
maze = Maze(config.width, config.height)

# 2. Instantiate and use your generator
gen = MazeGenerator(maze, config)
gen.generate()

# 3. Access the generated structure
# The grid is accessible as a 2D list of integers (bitmasks)
maze_structure = maze.grid 

# 4. Access a solution
solver = MazeSolver(maze, config)
solution_path = solver.solve()
print(f"Solution steps: {solution_path}")
```

## Team and Project Management
* **Roles:** * **aryahi:** Focused on core algorithmic logic, bitwise operations for wall tracking, and implementing the BFS solver.
  * **adahadda:** Focused on UI/UX, terminal rendering (ANSI graphics), Makefile/Packaging automation, and error handling architecture.
* **Anticipated planning and evolution:** We initially planned to build a simple sequential script. However, as we progressed, we realized the need for modularity. We pivoted our plan to adapt a clean Model-View-Controller (MVC) approach, separating the grid data from the terminal visualizer.
* **What worked well:** Pair programming was highly effective when debugging the complex bitmasking logic. The decision to use a virtual environment via Makefile from day one prevented dependency conflicts.
* **What could be improved:** We initially spent too much time manually debugging terminal cursor issues (`\033[H`) before realizing we needed a dedicated display function. Better initial planning for the animation loop would have saved time.
* **Specific tools used:** * **Git/GitHub** for version control and collaboration.
  * **VS Code** with Python extensions.
  * **virtualenv** for environment isolation.
  * **flake8** and **mypy** for strict code linting and type checking.

## Advanced Features
As part of the project bonuses, we implemented the following advanced features:
1. **Multiple Algorithms:** Added randomized **Prim's Algorithm** as an alternative generation method, which creates highly branching mazes with shorter dead ends.
2. **Display Options (Themes):** An interactive menu allows users to cycle through different color palettes (Matrix, Inferno, Ocean, Classic).
3. **Cinematic Animations:** Real-time dual-phase animation for the solver: visualizing the BFS exploration phase (yellow spread), followed by the path reconstruction phase (blue line).

## Resources
* **Classic References:**
  * *Wikipedia:* Depth-First Search, Prim's Algorithm, Breadth-First Search.
  * *ANSI Escape Codes Documentation:* For terminal cursor control and coloring.
* **AI Usage:** * AI (LLMs) was used as an interactive tutor to explain the best practices for modern Python packaging (`setup.py` vs `pyproject.toml`).
  * AI was utilized to help debug visual glitches in terminal overwriting (suggesting the use of the ANSI clear-line code `\033[K`) and to brainstorm complementary hex color codes for the terminal themes. Core algorithmic logic and project structure were written manually.