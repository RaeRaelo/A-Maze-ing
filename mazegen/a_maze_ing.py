import sys
import os
import traceback
from .config import load_config
from .output import save_maze
from .visualization import display_maze, user_inputs
from .maze import Maze
from .generator import MazeGenerator
from .solver import MazeSolver
from .constants import cycle_colors


def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')


def main() -> None:
    while True:
        if len(sys.argv) != 2:
            print("Usage: python3 -m mazegen.a_maze_ing config.txt")
            sys.exit(1)

        try:
            config_path = sys.argv[1]
            config = load_config(config_path)

            # 1. Generate
            maze = Maze(config.width, config.height)
            gen = MazeGenerator(maze, config)
            gen.generate(animate=True)

            # 2. Solve
            solver = MazeSolver(maze, config)
            solution = solver.solve()

            # 3. Display (This calls his function)

            show_solution = False

            # 4. Save
            save_maze(config, maze, config.output_file, solution)
            print(f"Maze saved to {config.output_file}")

            try:
                while True:
                    if show_solution:
                        display_maze(maze, config, solution)
                    else:
                        display_maze(maze, config, None)

                    choice = user_inputs()

                    if choice == "1":
                        print("Regenerating...")
                        break

                    elif choice == "2":
                        # Show just the maze (Solution = None)
                        show_solution = not show_solution

                    elif choice == "3":
                        theme_name = cycle_colors()
                        print(f"Switched to Theme: {theme_name}")
                        display_maze(maze, config, solution)

                    elif choice == "4":
                        print("\nGoodbye! 👋")
                        sys.exit()

                    else:
                        print("Invalid option, try again.")
            except KeyboardInterrupt:
                print("\nExiting...")
                sys.exit()
            except EOFError:
                print("\nExiting...")
                sys.exit()

        except Exception as e:
            print(f"An exception occurred: {type(e).__name__} - {e}")
            traceback.print_exc()
            sys.exit(1)


if __name__ == "__main__":
    main()
