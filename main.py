import chess

import chess.pgn

from textual.app import App, ComposeResult
from textual.widgets import Header, Footer, Static, Input

puzzles = [
    "6k1/5ppp/8/8/8/8/5PPP/3R2K1 w - - 0 1",
    "1r6/1p3p2/1P1R2pn/1rPpk3/p5P1/P3PP2/8/3R2K1 w - - 0 34",
]

for fen in puzzles:
    board = chess.Board(fen)
    while not board.is_checkmate():
        print(fen)
        print(board)
        move = input("Play checkmate in one move: ")
        try:
            board.push_san(move)
            if board.is_checkmate():
                print("Good job you checkmated your opponent.")
            elif not board.is_checkmate():
                print("That is not the correct move.")
                board.pop()
        except ValueError:
            print("That is an illegal/invalid move.")