import typing as t
from board import Board, CellType


class BaseVisualizer:
    def __init__(self, board: Board):
        self.board = board

    def visualize(self):
        raise NotImplementedError



class ConsoleVisualizer(BaseVisualizer):
    TEMPLATE = '\033[38;5;{}m{}\033[0m'
    BASE_COLOR_CODE = 15

    @staticmethod
    def color_map_generator():
        skip_colors = {ConsoleVisualizer.BASE_COLOR_CODE, 16, 17, 8, 0}
        for i in range(256):
            if i not in skip_colors:
                yield i

    def visualize(self, trace: t.Optional[t.List[int]] = None):
        color_map = {}
        color_map_generator = self.color_map_generator()
        for row in self.board.board:
            for cell in row:
                if cell.type == CellType.EMPTY:
                    color_code = self.BASE_COLOR_CODE
                else:
                    if id(cell.ref) not in color_map:
                        color_code = next(color_map_generator)
                        color_map[id(cell)] = color_code
                    else:
                        color_code = color_map[id(cell.ref)]
                arrow = ' '

                if cell.type == CellType.LADDER and cell.is_trigger:
                    arrow = '^'
                if cell.type == CellType.SNAKE and cell.is_trigger:
                    arrow = 'v'

                value = f'[ {cell.type.value}{arrow}]'
                to_print = self.TEMPLATE.format(color_code, value)
                print(to_print, end="")
            print()


def visualize_board(board: Board, method: str = 'console'):
    method_mapper = {
        'console': ConsoleVisualizer
    }
    method = method_mapper.get(method)

    if not method:
        raise ValueError(f"Invalid method, supported methods: {list(method_mapper.keys())}")
    visualizer = ConsoleVisualizer(board)
    visualizer.visualize()
