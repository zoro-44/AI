def printSolution(board):
    for row in board:
        print(" ".join("Q" if col else "." for col in row))
    print("\n")


def isSafe(board, row, col, n):
    # Check column
    for i in range(row):
        if board[i][col]:
            return False

    # Check left diagonal
    i, j = row, col
    while i >= 0 and j >= 0:
        if board[i][j]:
            return False
        i -= 1
        j -= 1

    # Check right diagonal
    i, j = row, col
    while i >= 0 and j < n:
        if board[i][j]:
            return False
        i -= 1
        j += 1

    return True


def solveNQueens(board, row, n):
    # Base case
    if row == n:
        printSolution(board)
        return True

    result = False

    for col in range(n):
        if isSafe(board, row, col, n):
            board[row][col] = 1

            result = solveNQueens(board, row + 1, n) or result

            # Backtracking
            board[row][col] = 0

    return result


def nQueens(n):
    board = [[0] * n for _ in range(n)]

    if not solveNQueens(board, 0, n):
        print("No solution exists.")
    else:
        print("Solutions printed above.")


# Run
nQueens(8)