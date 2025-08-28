import random
import typing as t
from enum import Enum

from typing import Annotated

RatioRange = Annotated[float, "must be between 0.0 and 0.5"]


class CellType(str, Enum):
    EMPTY = " "
    SNAKE = "S"
    LADDER = "L"


class Cell:
    """
    Represents a single cell in a grid or structure.
    """
    def __init__(self, type: CellType, row: int = None, col: int = None, is_trigger: bool = False):
        self.type = type
        self.row = row
        self.col = col
        self.is_trigger = is_trigger
        self._ref = None
        self._next_cell = None

    @property
    def ref(self):
        return self._ref

    @ref.setter
    def ref(self, value: 'Cell'):
        self._ref = value

    @property
    def next_cell(self):
        return self._next_cell

    @next_cell.setter
    def next_cell(self, value: 'Cell'):
        self._next_cell = value

    def __repr__(self):
        return f'[{self.type.value}]'



class Board:
    """
    Represents a game board structured for snake and ladder gameplay, with configurable
    dimensions and customizable snake/ladder ratios.
    """
    def __init__(self, height: int = 10, width: int = 10):
        self.height = height
        self.width = width
        self._board = self._init_empty()
        self._non_empty_rows = set()
        self.is_board_generated = False


    def __repr__(self):
        return f"{self._board}"


    @property
    def board(self):
        return self._board


    @property
    def start_point(self):
        return self._board[self.height - 1][0]

    @property
    def end_point(self):
        end_col = 0 if self.height % 2 == 0 else self.width - 1
        return self._board[0][end_col]


    def _init_empty(self) -> t.List[t.List[Cell]]:
        """
        Initializes an empty board with the specified dimensions. Each cell is assigned
        an empty cell type, along with its row and column positions. The cells are then
        linked together in a zigzag pattern by setting the `next_cell` attribute for
        each cell.

        :returns: A 2D list representing the initialized board, where each element is a
                  `Cell` object linked to its successive cell in a zigzag order.
        :rtype: list[list[Cell]]
        """
        board = [[Cell(CellType.EMPTY, row=row, col=col) for col in range(self.width)] for row in range(self.height)]
        row, col = self.height - 1, 0
        direction = 1

        for _ in range(self.width * self.height):
            next_col = col + direction
            if next_col < 0 or next_col >= self.width:
                next_col = col
                next_row = row - 1
                direction *= -1
            else:
                next_row = row

            board[row][col].next_cell = board[next_row][next_col]
            col = next_col
            row = next_row
        return board



    def pick_pair_with_conditions(self) -> t.Tuple[Cell, Cell]:
        skip_cells = {self.start_point, self.end_point}

        available_rows = set(range(0, self.height)) - self._non_empty_rows

        if len(available_rows) < 2:
            raise ValueError("Not enough rows")

        rows = random.sample(available_rows, 2)
        rows = sorted(rows)

        available_cells_1 = [cell for cell in self._board[rows[0]] if cell.type == CellType.EMPTY and cell not in skip_cells]
        available_cells_2 = [cell for cell in self._board[rows[1]] if cell.type == CellType.EMPTY and cell not in skip_cells]

        cell_1 = random.choice(available_cells_1)
        cell_2 = random.choice(available_cells_2)

        if len(available_cells_1) == 1:
            self._non_empty_rows.add(rows[0])
        if len(available_cells_2) == 1:
            self._non_empty_rows.add(rows[1])

        return cell_1, cell_2




    def generate(self, snake_ladder_ratio: RatioRange = 0.2) -> None:
        """
        :param snake_ladder_ratio: ratio of snake ladder cells in total board cells, if 0.2 then 20% of cells will be snake or ladder
        :return: none
        """

        if snake_ladder_ratio < 0.0 or snake_ladder_ratio > 0.5:
            raise ValueError("Invalid snake ladder ratio")

        if self.is_board_generated:
            return

        total_snake_ladder_cells = int((self.height * self.width * snake_ladder_ratio) / 2)
        filled_cells_count = 0

        for _ in range(total_snake_ladder_cells * 2):
            cell_type = CellType.SNAKE if filled_cells_count % 2 == 0 else CellType.LADDER


            try:
                higher_cell, lower_cell = self.pick_pair_with_conditions()
            except ValueError:
                print(f'Not enough rows to create a pair for cell_type: {cell_type.value}')
                continue

            if cell_type == CellType.LADDER:
                lower_cell.is_trigger = True
            if cell_type == CellType.SNAKE:
                higher_cell.is_trigger = True

            lower_cell.ref = higher_cell
            higher_cell.ref = lower_cell

            lower_cell.type = cell_type
            higher_cell.type = cell_type

            filled_cells_count += 1

            if filled_cells_count >= total_snake_ladder_cells:
                break

        self.is_board_generated = True



