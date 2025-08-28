import pytest

from board import Board, CellType


class TestBoard:



    def test_init(self):
        board = Board(3, 3)
        assert board.height == 3
        assert board.width == 3

        assert len(board._board) == 3
        assert len(board._board[0]) == 3



    def test_generate(self):
        board = Board(4, 4)
        board.generate(snake_ladder_ratio=0.5)

        non_empty_cells = 0
        for row in board._board:
            for cell in row:
                if cell.type != CellType.EMPTY:
                    non_empty_cells += 1

        assert non_empty_cells == 8


    def test_generate_empty(self):
        board = Board(0, 0)
        board.generate(snake_ladder_ratio=0.5)

        non_empty_cells = 0
        for row in board._board:
            for cell in row:
                if cell.type != CellType.EMPTY:
                    non_empty_cells += 1

        assert non_empty_cells == 0


    def test_generate_zero_ratio(self):
        board = Board(10, 10)
        board.generate(snake_ladder_ratio=0.0)

        non_empty_cells = 0
        for row in board._board:
            for cell in row:
                if cell.type != CellType.EMPTY:
                    non_empty_cells += 1

        assert non_empty_cells == 0


    def test_generate_invalid_ratio(self):
        board = Board(4, 4)
        with pytest.raises(ValueError):
            board.generate(snake_ladder_ratio=1.1)


