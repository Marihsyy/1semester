import random

SIZE = 4


def new_board():
    board = [[0] * SIZE for _ in range(SIZE)]
    add_tile(board)
    add_tile(board)
    return board


def add_tile(board):
    cells = [
        (row, col)
        for row in range(SIZE)
        for col in range(SIZE)
        if board[row][col] == 0
    ]
    if not cells:
        return

    row, col = random.choice(cells)
    board[row][col] = 4 if random.random() < 0.1 else 2


def merge_line(line):
    tiles = [value for value in line if value != 0]
    merged = []
    i = 0

    while i < len(tiles):
        if i + 1 < len(tiles) and tiles[i] == tiles[i + 1]:
            merged.append(tiles[i] * 2)
            i += 2
        else:
            merged.append(tiles[i])
            i += 1

    merged += [0] * (SIZE - len(merged))
    return merged


def transpose(board):
    return [list(row) for row in zip(*board)]


def reverse_rows(board):
    return [row[::-1] for row in board]


def move(board, direction):
    if direction == "left":
        result = [merge_line(row) for row in board]
    elif direction == "right":
        result = reverse_rows([merge_line(row) for row in reverse_rows(board)])
    elif direction == "up":
        result = transpose([merge_line(row) for row in transpose(board)])
    else:
        result = transpose(
            reverse_rows([merge_line(row) for row in reverse_rows(transpose(board))])
        )

    return result, result != board


def has_won(board):
    return any(2048 in row for row in board)


def can_move(board):
    for row in range(SIZE):
        for col in range(SIZE):
            if board[row][col] == 0:
                return True
            if col + 1 < SIZE and board[row][col] == board[row][col + 1]:
                return True
            if row + 1 < SIZE and board[row][col] == board[row + 1][col]:
                return True
    return False
