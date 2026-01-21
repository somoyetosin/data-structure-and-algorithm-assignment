import random
import sys


def is_safe(board, row, col, size):
    """
    method to check if a queen can be placed at (row, col) without being attacked
    by any queen currently on the board.
    """
    for r in range(size):
        c = board[r]
        if c == -1:
            continue

        # If we are checking the same queen (e.g. evaluating consistency)
        if r == row and c == col:
            continue

        # Same column check
        if c == col:
            return False

        # Diagonal check
        if abs(r - row) == abs(c - col):
            return False

    return True


def format_output(board):
    """
    Converts the internal 1D board representation to a list of lists of integers (coordinates).
    """
    return [[r, c] for r, c in enumerate(board) if c != -1]


def visualize_board(board, size):
    """
    Prints a visual representation of the board.
    """
    print(f"\nBoard Visualization ({size}x{size}):")
    print("  " + " ".join([str(i) for i in range(size)]))
    for r in range(size):
        row_str = f"{r} "
        for c in range(size):
            if board[r] == c:
                row_str += "Q "
            else:
                row_str += ". "
        print(row_str)
    print()


def nQueensLasVegas(size: int) -> tuple[bool, list[list[int]]]:
    """
    Las Vegas algorithm for N-Queens.
    Places queens row by row in random valid columns.
    Fails if a row has no valid columns.
    """
    board = [-1] * size

    for r in range(size):
        # Find all safe columns for this row
        safe_columns = []
        for c in range(size):
            if is_safe(board, r, c, size):
                safe_columns.append(c)

        if not safe_columns:
            # Failure: No safe place for this queen
            return False, format_output(board)

        # Pick a random safe column
        col = random.choice(safe_columns)
        board[r] = col

    return True, format_output(board)


def nQueensBacktracking(size: int) -> tuple[bool, list[list[int]]]:
    """
    Backtracking algorithm for N-Queens.
    """
    board = [-1] * size

    if solve_backtracking(board, 0, size):
        return True, format_output(board)
    else:
        return False, format_output(board)


def solve_backtracking(board, row, size):
    if row == size:
        return True

    for c in range(size):
        if is_safe(board, row, c, size):
            board[row] = c
            if solve_backtracking(board, row + 1, size):
                return True
            board[row] = -1  # Backtrack

    return False


def nQueensBacktrackingVersion2(size: int, startingPosition: tuple[int, int]) -> tuple[bool, list[list[int]]]:
    """
    Backtracking with a fixed starting position.
    """
    start_row, start_col = startingPosition

    # Basic validation
    if not (0 <= start_row < size and 0 <= start_col < size):
        print("Invalid starting position.")
        return False, []

    board = [-1] * size
    board[start_row] = start_col  # Pre-place the queen

    if solve_backtracking_version_2(board, 0, size, start_row):
        return True, format_output(board)
    else:
        return False, format_output(board)


def solve_backtracking_version_2(board, row, size, fixed_row):
    if row == size:
        return True

    # If this is the row with the fixed queen, skip placing and just verify/recurse
    if row == fixed_row:
        # Check if the fixed queen is safe with respect to PREVIOUS rows
        # (Downstream rows are empty, so no check needed yet)
        if is_safe(board, row, board[row], size):
            return solve_backtracking_version_2(board, row + 1, size, fixed_row)
        else:
            return False  # The fixed position was invalidated by previous placements

    for c in range(size):
        if is_safe(board, row, c, size):
            board[row] = c
            if solve_backtracking_version_2(board, row + 1, size, fixed_row):
                return True
            board[row] = -1  # Backtrack

    return False


def run_stats():
    """
    method to test run 10000 times to answer number 1e
    """
    print("Running stats (10000 runs)...")
    lv_success = 0
    runs = 10000
    n = 8
    for _ in range(runs):
        success, _ = nQueensLasVegas(n)
        if success:
            lv_success += 1

    print(f"Las Vegas Success Rate (N=8): {lv_success / runs * 100}%")

    # Backtracking is deterministic for a fixed start, success is 100% if a solution exists.
    # N=8 has solution.
    print(f"Backtracking Success Rate (N=8): A solution always exists for N=8, so 100% if implemented correctly.")


def main():
    print("--- N-Queens Solver ---")
    while True:
        try:
            size_input = input("Enter board size (e.g. 8) or 'q' to quit: ")
            if size_input.lower() == 'q':
                break

            n = int(size_input)
            if n < 4 and n != 1:
                print("Note: N-Queens has no solution for N=2, N=3.")

            print("Select Approach:")
            print("1. Backtracking")
            print("2. Las Vegas")
            print("3. Backtracking Version 2 (Fixed Start)")

            choice = input("Choice: ")

            success = False
            result = []

            # Show empty board first (Requirement 1b)
            print("Empty Board:")
            visualize_board([-1] * n, n)

            if choice == '1':
                success, result = nQueensBacktracking(n)
            elif choice == '2':
                success, result = nQueensLasVegas(n)
            elif choice == '3':
                r = int(input(f"Enter Row (0-{n - 1}): "))
                c = int(input(f"Enter Col (0-{n - 1}): "))
                success, result = nQueensBacktrackingVersion2(n, (r, c))
            else:
                print("Invalid choice")
                continue

            print(f"Result: {'Success' if success else 'Unsuccessful'}")

            # Convert result back to flat board for visualization
            final_board = [-1] * n
            for r, c in result:
                final_board[r] = c

            visualize_board(final_board, n)

        except ValueError:
            print("Invalid input! Please enter numbers.")
        except KeyboardInterrupt:
            sys.exit()


if __name__ == "__main__":
    main()