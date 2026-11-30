"""Detect a winning row of exactly five."""

def detect_row_win(board, col, y_start, x_start, d_y, d_x):
    x = x_start # need to modify x_start and y_start to get new squares
    y = y_start
    count = 0

    while 0 <= y < len(board) and 0 <= x < len(board):
        if board[y][x] == col:
            count += 1

        else:
            if count == 5:
                return True
            else:
                count = 0
            
        y += d_y
        x += d_x
    
    #if last square is at the edge of the square
    if count == 5:
        return True

    return False

def detect_rows_win(board, col):
    for i in range(len(board[0])):
        if detect_row_win(board, col, 0, i, 1, 0): #vertical
            return True
        if detect_row_win(board, col, 0, i, 1, 1): #upper left to bottom right
            return True
        if detect_row_win(board,col, 0, i, 1, -1): #upper right to bottom left
            return True
    
    for i in range(len(board)):
        if detect_row_win(board, col, i, 0, 0, 1): #horizontal
            return True
    
    for i in range(1, len(board)): #check second half of diagonals, start at 1 to avoid double counting
        if detect_row_win(board, col, i, 0, 1, 1): #upper left to bottom right
            return True
        if detect_row_win(board, col, i, len(board[0]) - 1, 1, -1): #upper right to bottom left
            return True
        
    return False
