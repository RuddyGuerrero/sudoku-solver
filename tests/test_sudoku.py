import time
import unittest

from Sudoku import is_valid_board, is_valid_move, solve


def parse(puzzle):
    """Convierte una cadena de 81 caracteres ('.' o '0' = vacío) en un tablero 9x9."""
    digits = [0 if c in ".0" else int(c) for c in puzzle]
    return [digits[r * 9:(r + 1) * 9] for r in range(9)]


EXAMPLE = parse(
    "608419705"
    "000020103"
    "217308906"
    "803000290"
    "051900060"
    "000040800"
    "500000010"
    "000805600"
    "082064000"
)

# Sudoku diseñado para ser el peor caso del backtracking que recorre las celdas en orden
HARD = parse(
    "........."
    ".....3.85"
    "..1.2...."
    "...5.7..."
    "..4...1.."
    ".9......."
    "5......73"
    "..2.1...."
    "....4...9"
)


def is_complete_solution(board, original):
    groups = [board[i] for i in range(9)]
    groups += [[board[i][j] for i in range(9)] for j in range(9)]
    groups += [
        [board[r][c] for r in range(br, br + 3) for c in range(bc, bc + 3)]
        for br in (0, 3, 6) for bc in (0, 3, 6)
    ]
    keeps_givens = all(
        original[i][j] in (0, board[i][j]) for i in range(9) for j in range(9)
    )
    return keeps_givens and all(sorted(g) == list(range(1, 10)) for g in groups)


class SolveTest(unittest.TestCase):
    def test_solves_example_board(self):
        original = [row[:] for row in EXAMPLE]
        solved = solve(EXAMPLE)
        self.assertTrue(is_complete_solution(solved, original))

    def test_returns_none_for_valid_but_unsolvable_board(self):
        board = [[0] * 9 for _ in range(9)]
        board[0] = [1, 2, 3, 4, 5, 6, 7, 8, 0]
        board[1][8] = 9  # la única opción para (0, 8) ya está en su columna
        self.assertTrue(is_valid_board(board))
        self.assertIsNone(solve(board))

    def test_solves_backtracking_worst_case_quickly(self):
        original = [row[:] for row in HARD]
        start = time.perf_counter()
        solved = solve(HARD)
        self.assertLess(time.perf_counter() - start, 5)
        self.assertTrue(is_complete_solution(solved, original))

    def test_returns_already_complete_board_unchanged(self):
        solved = solve([row[:] for row in EXAMPLE])
        copy = [row[:] for row in solved]
        self.assertEqual(solve(copy), solved)


class ValidationTest(unittest.TestCase):
    def test_is_valid_move_rejects_row_column_and_box_conflicts(self):
        board = [[0] * 9 for _ in range(9)]
        board[0][0] = 5
        self.assertFalse(is_valid_move(board, (0, 8), 5))  # misma fila
        self.assertFalse(is_valid_move(board, (8, 0), 5))  # misma columna
        self.assertFalse(is_valid_move(board, (2, 2), 5))  # mismo cuadrante
        self.assertTrue(is_valid_move(board, (4, 4), 5))

    def test_is_valid_board_detects_duplicates(self):
        board = [[0] * 9 for _ in range(9)]
        self.assertTrue(is_valid_board(board))
        board[0][0] = board[0][5] = 7
        self.assertFalse(is_valid_board(board))


if __name__ == "__main__":
    unittest.main()
