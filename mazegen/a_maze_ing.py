import sys
import os
import traceback
from .config import load_config
from .output import save_maze
from .visualization import display_maze, user_inputs
from .maze import Maze
from .generator import MazeGenerator
from .solver import MazeSolver
from .constants import cycle_colors, Color


def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')


def main() -> None:

    # 1. Check Arguments (Outside the loop)
    if len(sys.argv) != 2:
        print(f"{Color.RED_FG}Usage: python3 -m mazegen.a_maze_ing "
              f"config.txt{Color.RESET}")
        sys.exit(1)

    config_path = sys.argv[1]

    # Main Loop (For Regenerating)
    while True:
        try:
            # 2. Load Config
            config = load_config(config_path)

            # 3. Generate
            maze = Maze(config.width, config.height)
            gen = MazeGenerator(maze, config)
            clear_screen()  # Clean start
            gen_warning = gen.generate(animate=config.animate)
            # Ctrl+C here is now caught below

            # 4. Solve
            solver = MazeSolver(maze, config)
            solution = solver.solve()

            final_msg = ""

            if gen_warning:
                final_msg += f"{Color.RED_FG}{gen_warning}{Color.RESET}\n"

            if solution != "todo":
                final_msg += "Path found! Reconstructing..."
            else:
                final_msg += "No path found!"

            display_maze(maze, config, None, msg=final_msg)

            # 5. Save
            save_maze(config, maze, config.output_file, solution)

            show_solution = False

            # Inner Loop (Interactive Menu)
            while True:

                # Draw Maze
                if show_solution:
                    display_maze(maze, config, solution)
                else:
                    display_maze(maze, config, None)

                print(f"\n{Color.GREEN_FG}Maze saved to "
                      f"{config.output_file}{Color.RESET}")

                # Get Input
                choice = user_inputs()

                if choice == "1":
                    print("Regenerating...")
                    break  # Break inner loop -> Back to start of outer loop

                elif choice == "2":
                    # Show just the maze (Solution = None)
                    show_solution = not show_solution

                elif choice == "3":
                    theme_name = cycle_colors()
                    print(f"Switched to Theme: {theme_name}")
                    display_maze(maze, config, solution)
                    # Loop will repeat and redraw with new colors

                elif choice == "4":
                    print("\nGoodbye! 👋")
                    sys.exit(0)

                else:
                    print("Invalid option, try again.")

            # --- Error Handling Section ---
        except ValueError as e:
            # Catch Config errors nicely (No Traceback)
            print(f"\n{Color.RED_FG}Error: {e}{Color.RESET}")
            sys.exit(1)

        except (KeyboardInterrupt, EOFError):
            # Catch Ctrl+C nicely at ANY point
            print(f"\n\n{Color.RED_FG}Program interrupted by user. "
                  f"Goodbye!{Color.RESET}")
            sys.exit(0)

        except Exception as e:
            # Catch real bugs (With Traceback)
            print(f"\n{Color.RED_FG}Unexpected Error: {e}{Color.RESET}")
            traceback.print_exc()
            sys.exit(1)


if __name__ == "__main__":
    main()
