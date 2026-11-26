def print_sudoku(board):
    """
    Imprime el tablero de sudoku en la consola.
    
    Entrada:
        board (list of list of int): una matriz de 9x9 que representa el tablero
        de sudoku.
    
    Salida:
        None
    """

    # Iterar a través de las filas del tablero
    for i in range(9):
        # Imprimir una línea horizontal cada 3 filas
        if i % 3 == 0 and i != 0:
            print("- " * 11)
        # Iterar a través de las columnas del tablero
        for j in range(9):
            # Imprimir una línea vertical cada 3 columnas
            if j % 3 == 0 and j != 0:
                print("| ", end="")
            # Imprimir el valor en la celda actual
            print(board[i][j], end=" ")
        # Imprimir una línea nueva después de cada fila
        print()


def find_empty(board):
    """
    Encuentra la posición de la próxima celda vacía en el tablero de sudoku.
    
    Entrada:
        board (list of list of int): una matriz de 9x9 que representa el tablero
        de sudoku.
    
    Salida:
        tuple of int: una tupla que contiene las coordenadas de la próxima celda vacía 
        (fila, columna), o None si no hay celdas vacías.
    """

    # Iterar a través de todas las celdas del tablero
    for i in range(9):
        for j in range(9):
            # Si la celda actual está vacía, devolver su posición
            if board[i][j] == 0:
                return i, j
    # Si no hay celdas vacías, devolver None
    return None


def is_valid_move(board, pos, num):
    """
    Verifica si un número es válido en una posición determinada del tablero de sudoku.
    
    Entrada:
        board (list of list of int): una matriz de 9x9 que representa el tablero de
        sudoku.
        pos (tuple of int): una tupla que contiene las coordenadas de la posición en
        la que se desea colocar el número (fila, columna).
        num (int): el número que se desea colocar en la posición especificada.
   
    Salida:
        bool: True si el número es válido en la posición dada, False de lo contrario.
    """

    # Comprobar si el número ya está en la fila
    for i in range(9):
        if board[pos[0]][i] == num and pos[1] != i:
            return False
    # Comprobar si el número ya está en la columna
    for i in range(9):
        if board[i][pos[1]] == num and pos[0] != i:
            return False
    # Comprobar si el número ya está en el cuadrante
    x = (pos[0]) // 3
    y = (pos[1]) // 3
    for i in range(x * 3, (x + 1) * 3):
        for j in range(y * 3, (y + 1) * 3):
            if i == pos[0] and j == pos[1]:
                continue
            if board[i][j] == num:
                return False
    # Si el número no está en la fila, columna o cuadrante, es válido
    return True

def is_valid_board(board):
    """
    Verifica si el tablero de Sudoku dado es válido.

    Entrada:
        board (list[list[int]]): El tablero de Sudoku.

    Salida:
        bool: True si el tablero es válido, False en caso contrario.
    """

    for i in range(9):
        for j in range(9):
            if board[i][j] != 0:
                pos = (i, j)
                if not is_valid_move(board, pos, board[i][j]):
                    return False
    return True


def solve(board):
    """
    Resuelve el tablero de sudoku mediante backtracking.
    En cada paso elige la celda vacía con menos números posibles (heurística
    MRV, "minimum remaining values") y prueba esos números uno a uno. Si una
    elección lleva a un callejón sin salida, la deshace y prueba la siguiente.
    El tablero recibido se modifica en el lugar.

    Entrada:
        board (list of list of int): una matriz de 9x9 que representa el tablero de
        sudoku.

    Salida:
        list of list of int or None: una matriz de 9x9 que representa el tablero
        resuelto, o None si el tablero no se puede resolver.
    """

    # Conjuntos con los números ya usados en cada fila, columna y cuadrante
    rows = [set() for _ in range(9)]
    cols = [set() for _ in range(9)]
    boxes = [set() for _ in range(9)]
    empties = []
    for i in range(9):
        for j in range(9):
            num = board[i][j]
            if num == 0:
                empties.append((i, j))
            else:
                rows[i].add(num)
                cols[j].add(num)
                boxes[(i // 3) * 3 + j // 3].add(num)

    def candidates(i, j):
        # Números que no aparecen en la fila, la columna ni el cuadrante de la celda
        used = rows[i] | cols[j] | boxes[(i // 3) * 3 + j // 3]
        return [n for n in range(1, 10) if n not in used]

    def backtrack():
        # Si no quedan celdas vacías, el tablero está resuelto
        if not empties:
            return True
        # Elegir la celda con menos candidatos: así se descartan
        # los caminos imposibles mucho antes que recorriendo en orden
        best = min(range(len(empties)), key=lambda k: len(candidates(*empties[k])))
        i, j = empties.pop(best)
        b = (i // 3) * 3 + j // 3
        for num in candidates(i, j):
            board[i][j] = num
            rows[i].add(num)
            cols[j].add(num)
            boxes[b].add(num)
            if backtrack():
                return True
            # Deshacer la jugada y probar el siguiente candidato
            rows[i].remove(num)
            cols[j].remove(num)
            boxes[b].remove(num)
        board[i][j] = 0
        empties.insert(best, (i, j))
        return False

    return board if backtrack() else None


if __name__ == "__main__":

    # Ejemplo de tablero de Sudoku para resolver
    board = [
        [6, 0, 8, 4, 1, 9, 7, 0, 5],
        [0, 0, 0, 0, 2, 0, 1, 0, 3],
        [2, 1, 7, 3, 0, 8, 9, 0, 6],
        [8, 0, 3, 0, 0, 0, 2, 9, 0],
        [0, 5, 1, 9, 0, 0, 0, 6, 0],
        [0, 0, 0, 0, 4, 0, 8, 0, 0],
        [5, 0, 0, 0, 0, 0, 0, 1, 0],
        [0, 0, 0, 8, 0, 5, 6, 0, 0],
        [0, 8, 2, 0, 6, 4, 0, 0, 0],
    ]

    solution = solve(board)
    if solution is None:
        print("El tablero no tiene solución.")
    else:
        print_sudoku(solution)
