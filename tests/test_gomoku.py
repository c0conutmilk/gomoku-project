"""Tests for the Gomoku functions. Run with:  python run_tests.py"""

from board.board import make_empty_board, print_board, is_empty, full_board, put_seq_on_board
from detection.rows import is_bounded, detect_row, detect_rows
from ai.ai import search_max
from game.game import is_win, analysis

def test_is_empty():
    board  = make_empty_board(8)
    if is_empty(board):
        print("TEST CASE for is_empty PASSED")
    else:
        print("TEST CASE for is_empty FAILED")

def test_is_bounded():
    board = make_empty_board(8)
    x = 5; y = 1; d_x = 0; d_y = 1; length = 3
    put_seq_on_board(board, y, x, d_y, d_x, length, "w")
    print_board(board)
    
    y_end = 3
    x_end = 5

    if is_bounded(board, y_end, x_end, length, d_y, d_x) == 'OPEN':
        print("TEST CASE for is_bounded PASSED")
    else:
        print("TEST CASE for is_bounded FAILED")

def test_detect_row():
    board = make_empty_board(8)
    x = 5; y = 1; d_x = 0; d_y = 1; length = 3
    put_seq_on_board(board, y, x, d_y, d_x, length, "w")
    print_board(board)
    if detect_row(board, "w", 0,x,length,d_y,d_x) == (1,0):
        print("TEST CASE for detect_row PASSED")
    else:
        print("TEST CASE for detect_row FAILED")

def test_detect_rows():
    board = make_empty_board(8)
    x = 5; y = 1; d_x = 0; d_y = 1; length = 3; col = 'w'
    put_seq_on_board(board, y, x, d_y, d_x, length, "w")
    print_board(board)
    if detect_rows(board, col,length) == (1,0):
        print("TEST CASE for detect_rows PASSED")
    else:
        print("TEST CASE for detect_rows FAILED")

def test_search_max():
    board = make_empty_board(8)
    x = 5; y = 0; d_x = 0; d_y = 1; length = 4; col = 'w'
    put_seq_on_board(board, y, x, d_y, d_x, length, col)
    x = 6; y = 0; d_x = 0; d_y = 1; length = 4; col = 'b'
    put_seq_on_board(board, y, x, d_y, d_x, length, col)
    print_board(board)
    if search_max(board) == (4,6):
        print("TEST CASE for search_max PASSED")
    else:
        print("TEST CASE for search_max FAILED")

def easy_testset_for_main_functions():
    test_is_empty()
    test_is_bounded()
    test_detect_row()
    test_detect_rows()
    test_search_max()

def some_tests():
    board = make_empty_board(8)

    board[0][5] = "w"
    board[0][6] = "b"
    y = 5; x = 2; d_x = 0; d_y = 1; length = 3
    put_seq_on_board(board, y, x, d_y, d_x, length, "w")
    print_board(board)
    analysis(board)
    
    # Expected output:
    #       *0|1|2|3|4|5|6|7*
    #       0 | | | | |w|b| *
    #       1 | | | | | | | *
    #       2 | | | | | | | *
    #       3 | | | | | | | *
    #       4 | | | | | | | *
    #       5 | |w| | | | | *
    #       6 | |w| | | | | *
    #       7 | |w| | | | | *
    #       *****************
    #       Black stones:
    #       Open rows of length 2: 0
    #       Semi-open rows of length 2: 0
    #       Open rows of length 3: 0
    #       Semi-open rows of length 3: 0
    #       Open rows of length 4: 0
    #       Semi-open rows of length 4: 0
    #       Open rows of length 5: 0
    #       Semi-open rows of length 5: 0
    #       White stones:
    #       Open rows of length 2: 0
    #       Semi-open rows of length 2: 0
    #       Open rows of length 3: 0
    #       Semi-open rows of length 3: 1
    #       Open rows of length 4: 0
    #       Semi-open rows of length 4: 0
    #       Open rows of length 5: 0
    #       Semi-open rows of length 5: 0
    
    y = 3; x = 5; d_x = -1; d_y = 1; length = 2
    
    put_seq_on_board(board, y, x, d_y, d_x, length, "b")
    print_board(board)
    analysis(board)
    
    # Expected output:
    #        *0|1|2|3|4|5|6|7*
    #        0 | | | | |w|b| *
    #        1 | | | | | | | *
    #        2 | | | | | | | *
    #        3 | | | | |b| | *
    #        4 | | | |b| | | *
    #        5 | |w| | | | | *
    #        6 | |w| | | | | *
    #        7 | |w| | | | | *
    #        *****************
    #
    #         Black stones:
    #         Open rows of length 2: 1
    #         Semi-open rows of length 2: 0
    #         Open rows of length 3: 0
    #         Semi-open rows of length 3: 0
    #         Open rows of length 4: 0
    #         Semi-open rows of length 4: 0
    #         Open rows of length 5: 0
    #         Semi-open rows of length 5: 0
    #         White stones:
    #         Open rows of length 2: 0
    #         Semi-open rows of length 2: 0
    #         Open rows of length 3: 0
    #         Semi-open rows of length 3: 1
    #         Open rows of length 4: 0
    #         Semi-open rows of length 4: 0
    #         Open rows of length 5: 0
    #         Semi-open rows of length 5: 0
    #     
    
    y = 5; x = 3; d_x = -1; d_y = 1; length = 1
    put_seq_on_board(board, y, x, d_y, d_x, length, "b")
    print_board(board)
    analysis(board)
    
    #        Expected output:
    #           *0|1|2|3|4|5|6|7*
    #           0 | | | | |w|b| *
    #           1 | | | | | | | *
    #           2 | | | | | | | *
    #           3 | | | | |b| | *
    #           4 | | | |b| | | *
    #           5 | |w|b| | | | *
    #           6 | |w| | | | | *
    #           7 | |w| | | | | *
    #           *****************
    #        
    #        
    #        Black stones:
    #        Open rows of length 2: 0
    #        Semi-open rows of length 2: 0
    #        Open rows of length 3: 0
    #        Semi-open rows of length 3: 1
    #        Open rows of length 4: 0
    #        Semi-open rows of length 4: 0
    #        Open rows of length 5: 0
    #        Semi-open rows of length 5: 0
    #        White stones:
    #        Open rows of length 2: 0
    #        Semi-open rows of length 2: 0
    #        Open rows of length 3: 0
    #        Semi-open rows of length 3: 1
    #        Open rows of length 4: 0
    #        Semi-open rows of length 4: 0
    #        Open rows of length 5: 0
    #        Semi-open rows of length 5: 0

def check(name, actual, expected):
    status = "PASSED" if actual == expected else "FAILED"
    print(f"{status}: {name} (got {actual!r}, expected {expected!r})")

def test_is_win():
    # 1. Horizontal black runs of length 1-8 (the failing case from your report)
    for n in range(1, 9):
        board = make_empty_board(8)
        put_seq_on_board(board, 3, 0, 0, 1, n, "b")
        expected = "Black won" if n == 5 else "Continue playing"
        check(f"horizontal black length {n}", is_win(board), expected)

    # 2. Vertical, both diagonals (exactly 5)
    board = make_empty_board(8)
    put_seq_on_board(board, 1, 4, 1, 0, 5, "b")
    check("vertical 5", is_win(board), "Black won")

    board = make_empty_board(8)
    put_seq_on_board(board, 1, 1, 1, 1, 5, "b")
    check("down-right diagonal 5", is_win(board), "Black won")

    board = make_empty_board(8)
    put_seq_on_board(board, 1, 6, 1, -1, 5, "b")
    check("down-left diagonal 5", is_win(board), "Black won")

    # 3. Diagonals that start on the left/right edge (the branch that had the bug)
    board = make_empty_board(8)
    put_seq_on_board(board, 3, 0, 1, 1, 5, "b")
    check("down-right diagonal starting at left edge", is_win(board), "Black won")

    board = make_empty_board(8)
    put_seq_on_board(board, 3, 7, 1, -1, 5, "b")
    check("down-left diagonal starting at right edge", is_win(board), "Black won")

    # 4. Run of 6 in non-horizontal directions should NOT win
    board = make_empty_board(8)
    put_seq_on_board(board, 0, 2, 1, 0, 6, "b")
    check("vertical 6", is_win(board), "Continue playing")

    board = make_empty_board(8)
    put_seq_on_board(board, 0, 0, 1, 1, 6, "b")
    check("diagonal 6", is_win(board), "Continue playing")

    # 5. White wins
    board = make_empty_board(8)
    put_seq_on_board(board, 2, 1, 0, 1, 5, "w")
    check("white horizontal 5", is_win(board), "White won")

    # 6. Five black stones capped by white on both ends
    board = make_empty_board(8)
    board[0][0] = "w"
    board[0][6] = "w"
    put_seq_on_board(board, 0, 1, 0, 1, 5, "b")
    check("black 5 blocked on both ends", is_win(board), "Black won")

    # 7. Five at the very edge of the board (end-of-line check)
    board = make_empty_board(8)
    put_seq_on_board(board, 7, 3, 0, 1, 5, "b")
    check("black 5 touching right edge", is_win(board), "Black won")

    # 8. Two separate runs of 3 (no win)
    board = make_empty_board(8)
    put_seq_on_board(board, 0, 0, 0, 1, 3, "b")
    put_seq_on_board(board, 0, 4, 0, 1, 3, "b")
    check("two runs of 3, same row", is_win(board), "Continue playing")

    # 9. Empty board
    check("empty board", is_win(make_empty_board(8)), "Continue playing")

    # 10. Draw (full board, no exact-5 run anywhere)
    board = make_empty_board(8)
    for r in range(8):
        row = "bbwwbbww" if r % 2 == 0 else "wwbbwwbb"
        for c in range(8):
            board[r][c] = row[c]
    check("full board draw", is_win(board), "Draw")

def test_detect_rows_extra():
    # Open vs semi-open vs closed, length 3 white, horizontal
    board = make_empty_board(8)
    put_seq_on_board(board, 4, 2, 0, 1, 3, "w")          # open
    check("open 3", detect_rows(board, "w", 3), (1, 0))

    board = make_empty_board(8)
    put_seq_on_board(board, 4, 0, 0, 1, 3, "w")          # touches edge
    check("semi-open 3 (edge)", detect_rows(board, "w", 3), (0, 1))

    board = make_empty_board(8)
    put_seq_on_board(board, 4, 1, 0, 1, 3, "w")
    board[4][0] = "b"
    board[4][4] = "b"                                    # blocked both sides
    check("closed 3 (not counted)", detect_rows(board, "w", 3), (0, 0))

    # Down-left diagonal, length 2
    board = make_empty_board(8)
    put_seq_on_board(board, 2, 5, 1, -1, 2, "b")
    check("open diagonal 2", detect_rows(board, "b", 2), (1, 0))
