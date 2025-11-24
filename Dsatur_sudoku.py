# ============================================================
# Parse do Sudoku
# ============================================================
import time
def parse_sudoku(text):
    """Transforma texto em matriz 9x9. Usa '.' como vazio."""
    rows = text.strip().split("\n")
    grid = []
    for row in rows:
        row = row.replace(",", " ").split()
        grid.append([0 if c == "." else int(c) for c in row])
    return grid




def print_sudoku(grid):
    for r in range(9):
        print(" ".join(str(n) if n != 0 else "." for n in grid[r]))
    print()




# ============================================================
# Construção do grafo do Sudoku (81 células)
# ============================================================


def build_graph():
    """Cria grafo das 81 células: arestas entre células que não podem ter o mesmo número."""
    G = [[] for _ in range(81)]


    for r in range(9):
        for c in range(9):
            u = r * 9 + c


            # Mesma linha
            for cc in range(9):
                if cc != c:
                    G[u].append(r * 9 + cc)


            # Mesma coluna
            for rr in range(9):
                if rr != r:
                    G[u].append(rr * 9 + c)


            # Mesmo bloco 3x3
            br = (r // 3) * 3
            bc = (c // 3) * 3
            for i in range(3):
                for j in range(3):
                    rr, cc = br + i, bc + j
                    if rr != r or cc != c:
                        G[u].append(rr * 9 + cc)


    return G




# ============================================================
# DSATUR — Coloração Gulosa
# ============================================================


def dsatur_solve(initial_grid):
    """
    Resolve Sudoku via coloração gulosa (DSATUR).
    Pode falhar para Sudokus difíceis.
    """
    G = build_graph()
    color = [-1] * 81
    saturation = [set() for _ in range(81)]


    # Inserir as dicas iniciais como cores fixas
    for r in range(9):
        for c in range(9):
            if initial_grid[r][c] != 0:
                u = r * 9 + c
                color[u] = initial_grid[r][c]
                for v in G[u]:
                    saturation[v].add(initial_grid[r][c])


    # Loop principal do DSATUR
    for _ in range(81):
        uncolored = [u for u in range(81) if color[u] == -1]
        if not uncolored:
            break


        # Escolhe o vértice com maior saturação
        u = max(uncolored, key=lambda x: len(saturation[x]))


        # Tenta atribuir número válido
        assigned = False
        for num in range(1, 10):
            if num not in saturation[u]:  # cor permitida
                color[u] = num
                for v in G[u]:
                    saturation[v].add(num)
                assigned = True
                break


        if not assigned:
            return None  # DSATUR falhou


    # Converte para matriz 9x9
    result = [[0]*9 for _ in range(9)]
    for r in range(9):
        for c in range(9):
            result[r][c] = color[r*9 + c]


    return result




# ============================================================
# EXECUÇÃO
# ============================================================


sudoku_input =  """
5 . . . . . 4 2 7 
3 . 2 6 . . . 1 5 
1 . . 2 . . 6 8 .
. . . 3 . 5 8 . .
. 5 1 7 2 6 . 4 .
. 7 3 8 9  . . . .
6 . . 4 . 9 . 3 2
7 3 . 1 . . . . .
2 1 9 . . . 7 . ."""



# Troque o conteúdo acima pelo médio ou difícil quando quiser.


print("SUDOKU DE ENTRADA:")
grid = parse_sudoku(sudoku_input)
print_sudoku(grid)


# ---- medir tempo do DSATUR
start = time.time()
solution = dsatur_solve(grid)
elapsed = time.time() - start


print("RESULTADO DSATUR:")
if solution is None:
    print("DSATUR falhou (não conseguiu resolver).")
else:
    print_sudoku(solution)
print(f"Tempo de execução: {elapsed:.6f} segundos")


