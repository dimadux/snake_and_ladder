from board import Board
from visualizer import visualize_board
from solver import solve

board = Board(2, 2)
board.generate(snake_ladder_ratio=0.5)

visualize_board(board, method='console')

trace = solve(board)
print(trace)