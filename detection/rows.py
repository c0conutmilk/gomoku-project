"""Count open / semi-open rows of a given length."""

def is_bounded(board, y_end, x_end, length, d_y, d_x):
    open_ends = 0
    if y_end + d_y < 0 or y_end + d_y >= len(board) or x_end + d_x < 0 or x_end + d_x >= len(board): # looks at whether the square after the last is on the board or not
        pass
    elif board[y_end + d_y][x_end + d_x] == " ":
        open_ends += 1
    
    if (y_end - length * d_y) < 0 or (y_end - length * d_y) >= len(board) or (x_end - length * d_x) < 0 or (x_end - length * d_x) >= len(board): # looks at whether the square before the first is on the board or not
        pass
    elif board[y_end - length * d_y][x_end - length * d_x] == " ":
        open_ends += 1
    
    if open_ends == 2:
        return "OPEN"
    elif open_ends == 1:
        return "SEMIOPEN"
    elif open_ends == 0:
        return "CLOSED"

def detect_row(board, col, y_start, x_start, length, d_y, d_x):
    x = x_start # need to modify x_start and y_start to get new squares
    y = y_start
    open_seq_count = 0
    semi_open_seq_count = 0
    count = 0

    while 0 <= y < len(board) and 0 <= x < len(board):
        if board[y][x] == col:
            count += 1

        else:
            if count == length:
                status = is_bounded(board, y - d_y, x - d_x, length, d_y, d_x)

                if status == "OPEN":
                    open_seq_count += 1
                elif status == "SEMIOPEN":
                    semi_open_seq_count += 1
                count = 0
            else:
                count = 0 # this happens if the row is not the desired length
                
        y += d_y
        x += d_x
    
    # if last coloured square is at the edge of the board
    if count == length:
        status = is_bounded(board, y - d_y, x - d_x, length, d_y, d_x)

        if status == "OPEN":
            open_seq_count += 1
        elif status == "SEMIOPEN":
            semi_open_seq_count += 1
        count = 0

    return open_seq_count, semi_open_seq_count

def detect_rows(board, col, length):

    open_seq_count, semi_open_seq_count = 0, 0

    for i in range(len(board[0])):  # check top edge

        open_count, semi_open_count = detect_row(board, col, 0, i, length, 1, 0) #vertical
        open_seq_count += open_count
        semi_open_seq_count += semi_open_count

        open_count, semi_open_count = detect_row(board, col, 0, i, length, 1, 1) #upper left to bottom right
        open_seq_count += open_count
        semi_open_seq_count += semi_open_count

        open_count, semi_open_count = detect_row(board, col, 0, i, length, 1, -1) #upper right to bottom left
        open_seq_count += open_count
        semi_open_seq_count += semi_open_count
        
    for i in range(len(board)):
        open_count, semi_open_count = detect_row(board, col, i, 0, length, 0, 1) #horizontal
        open_seq_count += open_count
        semi_open_seq_count += semi_open_count

    for i in range(1, len(board)):  # check second half of diagonals, start at 1 to avoid double count

        open_count, semi_open_count = detect_row(board, col, i, 0, length, 1, 1) #upper left to bottom right
        open_seq_count += open_count
        semi_open_seq_count += semi_open_count

        open_count, semi_open_count = detect_row(board, col, i, len(board[0]) - 1, length, 1, -1) #upper right to bottom left
        open_seq_count += open_count
        semi_open_seq_count += semi_open_count

    return open_seq_count, semi_open_seq_count
