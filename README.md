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

- Clone the repository and navigate to the directory:
```bash
git clone <repository_url> a-maze-ing
cd a-maze-ing
```

- Install the project:
```bash
make install
```

- Run the generator with the configuration file:
```bash
make run
or
make
```
*(Alternatively: `python3 -m a_maze_ing config.txt`)*

### Packaging
To build the distributable Python package (`.tar.gz` and `.whl`):
```bash
python3 setup.py sdist bdist_wheel
```

## Configuration File Format
The program relies on a configuration file (e.g., `config.txt`) formatted as `KEY=VALUE` pairs. The complete structure requires the following keys:
* `WIDTH`: The width of the maze (integer >= 3).
* `HEIGHT`: The height of the maze (integer >= 3).
* `ENTRY`: The starting coordinate formatted as `x,y`.
* `EXIT`: The ending coordinate formatted as `x,y`.
* `OUTPUT_FILE`: The path/name of the file where the maze data will be saved.
* `PERFECT`: Boolean (`true` or `false`). `true` guarantees a single path between points, `false` adds random loops.
* `SEED`: Integer for reproducible random generation.

**Bonus/Custom Keys implemented:**
* `ALGORITHM`: `recursive` (default) or `prim`.
* `ANIMATE`: `true` or `false` to enable/disable visual terminal animations.

**Example:**
```ini
WIDTH=20
HEIGHT=15
ENTRY=0,0
EXIT=19,14
OUTPUT_FILE=output_maze.txt
PERFECT=true
ALGORITHM=recursive
ANIMATE=true
```

## Maze Generation Algorithm
### Chosen Algorithm
We chose the **Iterative Backtracker** (Depth-First Search) as our primary generation algorithm. 

### Why this algorithm?
We chose the Iterative Backtracker because it perfectly satisfies the requirement for a "Perfect Maze." It naturally creates long, winding, and complex corridors that are visually appealing and challenging to solve. From a technical standpoint, it is highly efficient to implement using a stack (or recursion) combined with bitmasking for walls, making the generation process extremely fast even for large grids we also used iterative specifically to avoid python's recursive limit.

## Code Reusability (API Usage)

### What is reusable and how?
The entire core logic of the project is decoupled from the terminal UI and packaged as a standalone Python module (`mazegen`). It can be easily imported into any future project, such as a 2D GUI game (e.g., Pac-Man) or a web backend.

### How to use the module in your own project:

After installing the package via `pip install mazegen-1.0.0-py3-none-any.whl`, you can generate and access a maze programmatically without triggering any terminal outputs.

```python
from mazegen.config import MazeConfig
from mazegen.maze import Maze
from mazegen.generator import MazeGenerator

# 1. Setup Configuration
# You only need to provide the core parameters (width, height).
# All other parameters (entry, exit, output_file, algorithm) have safe defaults.
config = MazeConfig(
    width=28, 
    height=31, 
    perfect=False,  # Optional: Default is False to create loops (ideal for Pac-Man)
    seed=42         # Optional: Pass a seed for reproducible levels
)

# 2. Instantiate the Maze and Generator
maze = Maze(config.width, config.height)
generator = MazeGenerator(maze, config)

# 3. Generate the Maze Structure
generator.generate()

# 4. Access the generated data safely
# Instead of accessing the raw 2D array directly, use the built-in get_cell(x, y) method.
# It automatically handles bounds-checking to prevent your game from crashing!
from mazegen.constants import Wall

x = 5
y = 5

# Safely get the wall bitmask at (5, 5)
cell_value = maze.get_cell(x, y)

if cell_value & Wall.NORTH:
    print("There is a wall to the North!")
if not (cell_value & Wall.EAST):
    print("The East path is open!")
```

## Team and Project Management
* **Roles:**
  * **HayRiX:** Focused on core algorithmic logic, bitwise operations for wall tracking, Packaging and implementing the BFS solver.
  * **RaeRaelo:** Focused on UI/UX, terminal rendering (ANSI graphics), Makefile automation, and error handling architecture.
* **Anticipated planning and evolution:** We initially planned to build a simple sequential script. However, as we progressed, we realized the need for modularity. We pivoted our plan to adapt a clean Model-View-Controller (MVC) approach, separating the grid data from the terminal visualizer.
* **What worked well:** Pair programming was highly effective when debugging the complex bitmasking logic.
* **What could be improved:** We initially spent too much time manually debugging terminal cursor issues (`\033[H`) before realizing we needed a dedicated display function. Better initial planning for the animation loop would have saved time.
* **Specific tools used:** * **Git/GitHub** (*and Discord hhhh*) for version control and collaboration.
  * **VS Code** with Python extensions.
  * **virtualenv** for environment isolation.
  * **flake8** and **mypy** for strict code linting and type checking.

## Advanced Features
As part of the project bonuses and to provide a premium user experience, we implemented the following advanced features:

1. **Multiple Algorithms:** Added randomized **Prim's Algorithm** as an alternative generation method, which creates highly branching mazes with shorter dead ends compared to the standard Recursive Backtracker.
2. **Display Options (Themes):** An interactive terminal menu allows users to seamlessly cycle through different custom color palettes (e.g., Matrix, Inferno, Ocean, Classic) dynamically.
3. **Maze Generation Animations:** Real-time visual feedback of the maze carving process. Users can watch the algorithms dynamically build the maze step-by-step.
4. **Solve Path Animations:** Visualizing the BFS pathfinding process. The game distinctively traces the final shortest path from the entry to the exit step-by-step.
5. **Interactive Animation Toggle (In-Game Menu):** Instead of relying solely on static configuration files, we built a live toggle directly into the interactive CLI menu (Option 4). Users can dynamically turn the solution animations ON or OFF on the fly, allowing them to instantly see the path or enjoy the cinematic reconstruction without restarting the program!
6. **Changeing speed:** You can change animation speed from the constants.py file --> [VISUALIZATION_ANIMATION_SPEED](mazegen/constants.py)

## Resources
* **Classic References:**
  * *Wikipedia:* Depth-First Search, Prim's Algorithm, Breadth-First Search.
  * *ANSI Escape Codes Documentation:* For terminal cursor control and real-time color rendering.
* **Stack Overflow:**
  * *BFS Optimization:* A crucial thread explaining why `collections.deque` provides $O(1)$ time complexity for `popleft()` compared to the $O(N)$ of standard Python lists. This elegant trick reduced the solving time for massive mazes from minutes to milliseconds.
  * *Bitwise Maze Generation:* Discussions on using bitwise operators (`&= ~wall`) to carve passages. This approach replaced what could have been 50+ lines of verbose object-state checking with a single, highly efficient mathematical operation.
* **Reddit:**
  * *r/proceduralgeneration:* Threads discussing the "RecursionError: maximum recursion depth exceeded" in standard Backtrackers. This inspired the shift to an **Iterative Stack** approach (using the `stuck` list) to safely generate extremely large mazes without crashing Python.
  * *r/gamedev:* Tips on making "Perfect" mazes "Imperfect". A discussion here helped fine-tune the magic formula of removing exactly 5% of walls to create confusing loops without turning the maze into an open grid.
* **YouTube:**
  * *The Coding Train (Daniel Shiffman):* "Coding Challenge #10: Maze Generator" excellent visual explanation of the backtracking algorithm.
  * *Computerphile:* "Maze Solving" great theoretical breakdown of how graph algorithms apply to grid environments.
* **Peers:**
  * Huge thanks to [abantari, aghafir] for the rigorous playtesting and trying to break the UI, and [ychabane, hrabh, akouiss, ybajdou, ael-biss].
* **AI Usage:** * AI was used as an interactive tutor to explain the best practices for modern Python packaging (`setup.py` vs `pyproject.toml`).
  * AI was utilized to help debug visual glitches in terminal overwriting (suggesting the use of the ANSI clear-line code `\033[K`). Core algorithmic logic and project structure were written manually.
