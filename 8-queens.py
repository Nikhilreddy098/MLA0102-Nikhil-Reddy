bdef is_safe(board, row, col):
    for i in range(row):
        if board[i] == col or abs(board[i] - col) == abs(i - row):
            return False
    return True

def solve(board, row, n):
    if row == n:
        print("One valid solution:")
        for i in range(n):
            line = ""
            for j in range(n):
                line += "Q " if board[i] == j else ". "
            print(line)
        return True  # stop after finding one
    for col in range(n):
        if is_safe(board, row, col):
            board[row] = col
            if solve(board, row + 1, n):  # stop recursion
                return True
    return False

n = 8
solve([-1]*n, 0, n)
