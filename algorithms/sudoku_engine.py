
def validate_board(board):
    if len(board) != 9:
        return False

    for row in board:
        if len(row) != 9:
            return False

        for value in row:
            if not isinstance(value, int) or value < 0 or value > 9:
                return False

    for i in range(9):
        row_values = [x for x in board[i] if x != 0]
        if len(row_values) != len(set(row_values)):
            return False

        column_values = [board[r][i] for r in range(9) if board[r][i] != 0]
        if len(column_values) != len(set(column_values)):
            return False

    for box_row in range(0, 9, 3):
        for box_col in range(0, 9, 3):
            values = []

            for r in range(box_row, box_row + 3):
                for c in range(box_col, box_col + 3):
                    value = board[r][c]

                    if value != 0:
                        values.append(value)

            if len(values) != len(set(values)):
                return False

    return True


def find_empty(board):
    for row in range(9):
        for col in range(9):
            if board[row][col] == 0:
                return row, col

    return None


def get_candidates(board, row, col):
    if board[row][col] != 0:
        return set()

    used = set(board[row])

    used.update(board[r][col] for r in range(9))

    box_row = (row // 3) * 3
    box_col = (col // 3) * 3

    for r in range(box_row, box_row + 3):
        for c in range(box_col, box_col + 3):
            used.add(board[r][c])

    return set(range(1, 10)) - used


def is_complete(board):
    return validate_board(board) and find_empty(board) is None
