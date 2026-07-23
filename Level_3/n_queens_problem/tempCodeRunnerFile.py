# ==========================================================
# N-QUEENS PROBLEM SOLVER
# Codveda Technologies Python Internship
# Level 3 - Task 3
# ==========================================================


import time
import os


OUTPUT_FILE = "solutions.txt"


# ==========================================================
# DISPLAY FUNCTIONS
# ==========================================================

def print_separator():
    """
    Print a separator line.
    """

    print("=" * 70)



def print_heading(title):
    """
    Display a formatted heading.
    """

    print_separator()

    print(title.center(70))

    print_separator()



# ==========================================================
# FILE HANDLING
# ==========================================================

def initialize_output_file():
    """
    Create or clear the output file.
    """

    with open(
        OUTPUT_FILE,
        "w",
        encoding="utf-8"
    ) as file:

        file.write(
            "N-Queens Problem Solutions\n"
        )

        file.write(
            "=" * 40 + "\n\n"
        )



# ==========================================================
# BOARD FUNCTIONS
# ==========================================================

def create_board(size):
    """
    Create an empty chessboard.
    """

    board = []

    for _ in range(size):

        row = []

        for _ in range(size):

            row.append(".")

        board.append(row)

    return board



def print_board(board):
    """
    Display the chessboard.
    """

    print()

    size = len(board)

    print("   ", end="")

    for column in range(size):

        print(f"{column + 1:^3}", end="")

    print()

    print("   " + "---" * size)

    for row in range(size):

        print(f"{row + 1:>2}|", end=" ")

        for column in range(size):

            print(
                board[row][column],
                end="  "
            )

        print()

    print()



# ==========================================================
# USER INPUT
# ==========================================================

def get_board_size():
    """
    Get board size from the user.
    """

    while True:

        try:

            size = int(
                input(
                    "Enter the value of N (4-10): "
                )
            )

            if size < 4:

                print(
                    "\nN must be at least 4."
                )

                continue

            if size > 10:

                print(
                    "\nMaximum supported value is 10."
                )

                continue

            return size

        except ValueError:

            print(
                "\nPlease enter a valid integer."
            )



# ==========================================================
# MENU
# ==========================================================

def display_menu():
    """
    Display application menu.
    """

    print_heading(
        "N-QUEENS PROBLEM SOLVER"
    )

    print("1. Solve N-Queens Problem")
    print("2. View Saved Solutions")
    print("3. About Project")
    print("4. Exit")

    print_separator()

# ==========================================================
# SAFETY CHECKING
# ==========================================================

def is_safe(board, row, column, size):
    """
    Check whether a queen can be placed safely.
    """

    # Check same column

    for previous_row in range(row):

        if board[previous_row][column] == "Q":

            return False


    # Check upper-left diagonal

    current_row = row - 1

    current_column = column - 1

    while current_row >= 0 and current_column >= 0:

        if board[current_row][current_column] == "Q":

            return False

        current_row -= 1

        current_column -= 1


    # Check upper-right diagonal

    current_row = row - 1

    current_column = column + 1

    while current_row >= 0 and current_column < size:

        if board[current_row][current_column] == "Q":

            return False

        current_row -= 1

        current_column += 1


    return True



# ==========================================================
# SAVE SOLUTION
# ==========================================================

def copy_solution(board):
    """
    Create a deep copy of the board.
    """

    solution = []

    for row in board:

        solution.append(row.copy())

    return solution



# ==========================================================
# BACKTRACKING ALGORITHM
# ==========================================================

def solve_n_queens(
    board,
    row,
    size,
    solutions
):
    """
    Solve the N-Queens problem using backtracking.
    """

    if row == size:

        solutions.append(
            copy_solution(board)
        )

        return


    for column in range(size):

        if is_safe(
            board,
            row,
            column,
            size
        ):

            board[row][column] = "Q"

            solve_n_queens(
                board,
                row + 1,
                size,
                solutions
            )

            board[row][column] = "."

# ==========================================================
# DISPLAY SOLUTIONS
# ==========================================================

def display_solution(board, solution_number):
    """
    Display a single solution.
    """

    print_heading(
        f"SOLUTION {solution_number}"
    )

    print_board(board)



# ==========================================================
# SAVE SOLUTIONS
# ==========================================================

def save_solution(board, solution_number):
    """
    Save one solution into the output file.
    """

    with open(
        OUTPUT_FILE,
        "a",
        encoding="utf-8"
    ) as file:

        file.write(
            f"Solution {solution_number}\n"
        )

        file.write(
            "-" * 40 + "\n"
        )


        size = len(board)


        for row in range(size):

            line = " ".join(
                board[row]
            )

            file.write(
                line + "\n"
            )


        file.write("\n")



# ==========================================================
# DISPLAY ALL SOLUTIONS
# ==========================================================

def display_all_solutions(solutions):
    """
    Display all generated solutions.
    """

    if not solutions:

        print(
            "\nNo solution exists."
        )

        return


    for index, solution in enumerate(
        solutions,
        start=1
    ):

        display_solution(
            solution,
            index
        )



# ==========================================================
# SAVE ALL SOLUTIONS
# ==========================================================

def save_all_solutions(solutions):
    """
    Save every generated solution.
    """

    initialize_output_file()


    for index, solution in enumerate(
        solutions,
        start=1
    ):

        save_solution(
            solution,
            index
        )


    print(
        f"\n{len(solutions)} solution(s) saved to "
        f"'{OUTPUT_FILE}'."
    )



# ==========================================================
# VIEW SAVED SOLUTIONS
# ==========================================================

def view_saved_solutions():
    """
    Display previously saved solutions.
    """

    print_heading(
        "SAVED SOLUTIONS"
    )


    if not os.path.exists(
        OUTPUT_FILE
    ):

        print(
            "No saved solutions found."
        )

        return


    with open(
        OUTPUT_FILE,
        "r",
        encoding="utf-8"
    ) as file:

        print(
            file.read()
        )


# ==========================================================
# STATISTICS
# ==========================================================

def display_statistics(size, total_solutions, execution_time):
    """
    Display solving statistics.
    """

    print_heading(
        "EXECUTION STATISTICS"
    )

    print(
        f"Board Size           : {size} x {size}"
    )

    print(
        f"Total Solutions      : {total_solutions}"
    )

    print(
        f"Execution Time       : "
        f"{execution_time:.6f} seconds"
    )

    print_separator()



# ==========================================================
# SOLVING WORKFLOW
# ==========================================================

def solve_problem():
    """
    Solve the N-Queens problem.
    """

    print_heading(
        "SOLVE N-QUEENS PROBLEM"
    )


    size = get_board_size()


    board = create_board(
        size
    )


    solutions = []


    start_time = time.perf_counter()


    solve_n_queens(
        board,
        0,
        size,
        solutions
    )


    end_time = time.perf_counter()


    execution_time = (
        end_time - start_time
    )


    if not solutions:

        print(
            "\nNo solution exists."
        )

        return


    display_all_solutions(
        solutions
    )


    save_all_solutions(
        solutions
    )


    display_statistics(
        size,
        len(solutions),
        execution_time
    )



# ==========================================================
# ABOUT PROJECT
# ==========================================================

def about_project():
    """
    Display project information.
    """

    print_heading(
        "ABOUT PROJECT"
    )

    print(
        "Project Name : N-Queens Problem Solver"
    )

    print(
        "Internship   : Codveda Technologies"
    )

    print(
        "Level        : Level 3"
    )

    print(
        "Task         : Task 3"
    )

    print()

    print(
        "Features:"
    )

    print(
        "- 2D Chessboard Representation"
    )

    print(
        "- Backtracking Algorithm"
    )

    print(
        "- Safe Queen Placement"
    )

    print(
        "- Display All Solutions"
    )

    print(
        "- Save Solutions to File"
    )

    print(
        "- Execution Statistics"
    )

    print_separator()


# ==========================================================
# MENU HANDLER
# ==========================================================

def process_choice(choice):
    """
    Process the user's menu choice.
    """

    if choice == "1":

        solve_problem()


    elif choice == "2":

        view_saved_solutions()


    elif choice == "3":

        about_project()


    elif choice == "4":

        print(
            "\nThank you for using the N-Queens Problem Solver."
        )

        return False


    else:

        print(
            "\nInvalid choice. Please select a valid option."
        )


    return True



# ==========================================================
# APPLICATION INTRODUCTION
# ==========================================================

def welcome_screen():
    """
    Display the welcome screen.
    """

    print_heading(
        "WELCOME"
    )

    print(
        "N-Queens Problem Solver"
    )

    print()

    print(
        "This application demonstrates the"
    )

    print(
        "Backtracking Algorithm by solving"
    )

    print(
        "the classic N-Queens Problem."
    )

    print()

    print(
        "Features:"
    )

    print(
        "• 2D Chessboard Representation"
    )

    print(
        "• Recursive Backtracking"
    )

    print(
        "• Safe Position Validation"
    )

    print(
        "• Display All Solutions"
    )

    print(
        "• Save Solutions to File"
    )

    print(
        "• Execution Statistics"
    )

    print_separator()

    input(
        "Press Enter to continue..."
    )



# ==========================================================
# APPLICATION INITIALIZATION
# ==========================================================

def initialize_application():
    """
    Prepare the application.
    """

    if not os.path.exists(
        OUTPUT_FILE
    ):

        initialize_output_file()


    welcome_screen()

# ==========================================================
# MAIN APPLICATION
# ==========================================================

def main():
    """
    Main function of the application.
    """

    initialize_application()


    while True:

        display_menu()


        choice = input(
            "Enter your choice (1-4): "
        ).strip()


        continue_program = process_choice(
            choice
        )


        if not continue_program:

            break


        input(
            "\nPress Enter to return to the Main Menu..."
        )

        print("\n" * 2)



# ==========================================================
# PROGRAM EXECUTION
# ==========================================================

if __name__ == "__main__":

    main()