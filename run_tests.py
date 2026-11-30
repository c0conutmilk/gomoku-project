"""Runs the test functions."""

from tests.test_gomoku import test_is_win, test_detect_rows_extra, easy_testset_for_main_functions

if __name__ == '__main__':
    test_is_win()
    test_detect_rows_extra()
    easy_testset_for_main_functions()
