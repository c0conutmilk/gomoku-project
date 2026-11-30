"""Computer player: scoring and move search."""

from detection.rows import detect_rows

def score(board):
    MAX_SCORE = 100000
    
    open_b = {}
    semi_open_b = {}
    open_w = {}
    semi_open_w = {}
    
    for i in range(2, 6):
        open_b[i], semi_open_b[i] = detect_rows(board, "b", i)
        open_w[i], semi_open_w[i] = detect_rows(board, "w", i)
        
    
    if open_b[5] >= 1 or semi_open_b[5] >= 1:
        return MAX_SCORE
    
    elif open_w[5] >= 1 or semi_open_w[5] >= 1:
        return -MAX_SCORE
        
    return (-10000 * (open_w[4] + semi_open_w[4])+ 
            500  * open_b[4]                     + 
            50   * semi_open_b[4]                + 
            -100  * open_w[3]                    + 
            -30   * semi_open_w[3]               + 
            50   * open_b[3]                     + 
            10   * semi_open_b[3]                +  
            open_b[2] + semi_open_b[2] - open_w[2] - semi_open_w[2])

def search_max(board):
    best_score = None
    move_y = 0
    move_x = 0
    for i in range(len(board)):
        for j in range(len(board[i])):
            if board[i][j] != " ":
                continue
            board[i][j] = "b"
            if best_score is None or score(board) > best_score:
                best_score = score(board)
                move_y = i
                move_x = j
            board[i][j] = " "
    return move_y, move_x
