import chess

import chess.pgn

from textual.app import App, ComposeResult
from textual.widgets import Header, Footer, Static, Input

puzzles = [
    "6k1/5ppp/8/8/8/8/5PPP/3R2K1 w - - 0 1",
    "1r6/1p3p2/1P1R2pn/1rPpk3/p5P1/P3PP2/8/3R2K1 w - - 0 34",
]

class MyApp(App):
    def __init__(self):
        super().__init__()
        self.puzzles = [
            "6k1/5ppp/8/8/8/8/5PPP/3R2K1 w - - 0 1",
            "1r6/1p3p2/1P1R2pn/1rPpk3/p5P1/P3PP2/8/3R2K1 w - - 0 34",
        ]
        self.index = 0
        self.board = chess.Board(self.puzzles[self.index])

    def compose(self) -> ComposeResult:
        yield Header()
        yield Static(str(self.board), id="board")
        yield Static("Play checkmate in one move:", id="status")
        yield Input(placeholder="Enter move...")
        yield Footer()

    def on_input_submitted(self, event: Input.Submitted) -> None:
        move = event.value.strip()
        event.input.value = ""
        status = self.query_one("#status", Static)
        board_widget = self.query_one("#board", Static)
        try:
            self.board.push_san(move)
            board_widget.update(str(self.board))
            if self.board.is_checkmate():
                status.update("Good job you checkmated your opponent!")
            else:
                status.update("That is not the correct move.")
                self.board.pop()
                board_widget.update(str(self.board))
        except ValueError:
            status.update("That is an illegal/invalid move.")

MyApp().run()