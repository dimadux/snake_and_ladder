import solver
from board import Board, CellType


class TestSolver:


    def test_solve_small_empty(self):
        board = Board(2, 2)
        board.generate(snake_ladder_ratio=0.0)

        trace = solver.solve(board)
        assert trace == [3]

        board = Board(2, 3)
        board.generate(snake_ladder_ratio=0.0)

        trace = solver.solve(board)
        assert trace == [5]