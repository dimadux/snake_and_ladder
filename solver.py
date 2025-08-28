from collections import deque
from board import CellType


def solve(board):

    graph = [[float('inf') for _ in range(board.width)] for _ in range(board.height)]

    end_trace = None

    queue = deque([(board.start_point, 0, [])])

    while queue:
        cell, moves_count, trace = queue.popleft()
        next_pool = []
        for roll in range(1,7):
            if cell is board.end_point:
                break


            cell = cell.next_cell

            if graph[cell.row][cell.col] > moves_count + 1:
                graph[cell.row][cell.col] = moves_count + 1

                if cell is board.end_point:
                    end_trace = trace + [roll]

            if cell.type == CellType.LADDER and cell.is_trigger:

                if graph[cell.ref.row][cell.ref.col] > moves_count + 1:
                    graph[cell.ref.row][cell.ref.col] = moves_count + 1
                    queue.append((cell.ref, moves_count + 1, trace + [roll]))

            if not (cell.type == CellType.SNAKE and cell.is_trigger):
                next_pool.append((cell, moves_count + 1, trace + [roll]))

        if next_pool:
            queue.append(next_pool[-1])

    return end_trace









