import chess

import chess.pgn

from textual.app import App, ComposeResult
from textual.widgets import Header, Footer, Static, Input

board = chess.Board("8/5kp1/4n1p1/3Q1pP1/2pP4/2Bq4/r2N4/1R1K4 b - - 8 44")

move = input("Play mate in one move: ")

legal_moves = board.legal_moves

try:
    board.push_san(move)
    if board.is_checkmate():
        print("Good job, you checkmated your opponent!")
    elif board.is_checkmate() == False:
        print("Not the correct move.")
except ValueError:
        print("Not a valid move.")