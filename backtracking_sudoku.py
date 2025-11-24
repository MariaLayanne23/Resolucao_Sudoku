import time

def parse_sudoku(text):
    rows = text.strip().split("\n")
    grid = []
    for row in rows:
        row = row.replace(",", " ").split()
        grid.append([0 if c == "." else int(c) for c in row])
    return grid

def print_sudoku(grid):
    for i in range(9):
        row = ""
        for j in range(9):
            val = grid[i][j]
            row += f"{val if val != 0 else '.'} "
            if (j + 1) % 3 == 0 and j < 8:
                row += "| "
        print(row)
        if (i + 1) % 3 == 0 and i < 8:
            print("-" * 21)

def find_empty(grid):
    for r in range(9):
        for c in range(9):
            if grid[r][c] == 0:
                return r, c
    return None

def is_valid(grid, row, col, num):
    if num in grid[row]:
        return False

    for r in range(9):
        if grid[r][col] == num:
            return False

    br = (row // 3) * 3
    bc = (col // 3) * 3
    for r in range(br, br + 3):
        for c in range(bc, bc + 3):
            if grid[r][c] == num:
                return False

    return True

def solve_sudoku(grid):
    pos = find_empty(grid)
    if not pos:
        return True

    row, col = pos

    for num in range(1, 10):
        if is_valid(grid, row, col, num):
            grid[row][col] = num
            if solve_sudoku(grid):
                return True
            grid[row][col] = 0

    return False


sudoku_text =  """
5 . . . . . 4 2 7 
3 . 2 6 . . . 1 5 
1 . . 2 . . 6 8 .
. . . 3 . 5 8 . .
. 5 1 7 2 6 . 4 .
. 7 3 8 9  . . . .
6 . . 4 . 9 . 3 2
7 3 . 1 . . . . .
2 1 9 . . . 7 . ."""


grid = parse_sudoku(sudoku_text)

print("Sudoku inicial:")
print_sudoku(grid)

start = time.time()
solved = solve_sudoku(grid)
end = time.time()

print("\n--------------------------------------")
if solved:
    print("Sudoku resolvido!")
    print_sudoku(grid)
else:
    print("Não foi possível resolver o Sudoku.")
print(f"Tempo de execução: {end - start:.6f} segundos")
print("--------------------------------------\n")


