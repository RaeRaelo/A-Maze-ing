import sys
import os
import time
import traceback
from mazegen.config import load_config, MazeConfig
from mazegen.output import save_maze
from mazegen.visualization import display_maze, user_inputs
from mazegen.maze import Maze
from mazegen.generator import MazeGenerator
from mazegen.solver import MazeSolver
from mazegen.constants import cycle_colors, Color
from mazegen.constants import VISUALIZATION_ANIMATION_SPEED


def clear_screen() -> None:
    os.system('clear')


def animate_solution(maze: Maze, config: MazeConfig, solution: str) -> None:
    if solution != "todo":
        partial_sol = ""
        for step in solution:
            partial_sol += step
            display_maze(maze, config, partial_sol,
                         msg="Reconstructing path...")
            time.sleep(VISUALIZATION_ANIMATION_SPEED)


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
            solution = solver.solve(animate=False)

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
            show_animation = False
            play_animation = False
            status_message = ""

            # Inner Loop (Interactive Menu)
            while True:
                clear_screen()

                # Draw Maze
                if show_solution:
                    if play_animation and show_animation:
                        animate_solution(maze, config, solution)
                        play_animation = False
                    display_maze(maze, config, solution, msg=status_message)
                else:
                    display_maze(maze, config, None, msg=status_message)

                print(f"\n{Color.GREEN_FG}Maze saved to "
                      f"{config.output_file}{Color.RESET}")

                # Get Input
                choice = user_inputs(show_animation, show_solution)

                if choice == "1":
                    status_message = "Regenerating..."
                    break  # Break inner loop -> Back to start of outer loop

                elif choice == "2":
                    # Show just the maze (Solution = None)
                    show_solution = not show_solution
                    play_animation = True
                    status_message = ""

                elif choice == "3":
                    theme_name = cycle_colors()
                    status_message = f"Switched to Theme: {theme_name}"

                elif choice == "4":
                    show_animation = not show_animation
                    status_message = "Animation is now "
                    f"{'ON' if show_animation else 'OFF'}"
                    play_animation = True

                elif choice == "5":
                    print("\nGoodbye! 👋")
                    sys.exit(0)

                else:
                    status_message = "Invalid option, try again."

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
