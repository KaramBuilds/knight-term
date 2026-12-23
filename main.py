import chess

import chess.pgn

from textual.app import App, ComposeResult
from textual.widgets import Header, Footer, Static, Input

class MyApp(App):
    def __init__(self):
        super().__init__()
        self.puzzles = [
            "6k1/5ppp/8/8/8/8/5PPP/3R2K1 w - - 0 1",
            "1r6/1p3p2/1P1R2pn/1rPpk3/p5P1/P3PP2/8/3R2K1 w - - 0 34",
        ]
        self.index = 0
        self.board = chess.Board(self.puzzles[self.index])
    def render_board(self) -> str:
        pieces = {
            "K": "♔", "Q": "♕", "R": "♖", "B": "♗", "N": "♘", "P": "♙",
            "k": " ♚ ", "q": "♛", "r": "♜", "b": "♝", "n": "♞", "p": "♟",
        }
        lines = []
        for rank in range(7, -1, -1):
            row = f"[dim] {rank + 1} [/]"
            for file in range(8):
                piece = self.board.piece_at(chess.square(file, rank))
                symbol = pieces[piece.symbol()] if piece else " "
                bg = "#eeeed2" if (rank + file) % 2 == 1 else "#769656"
                row += f"[bold #111111 on {bg}] {symbol} [/]"
            lines.append(row)
        lines.append("[dim]    a  b  c  d  e  f  g  h [/]")
        return "\n".join(lines)

         

    def compose(self) -> ComposeResult:
        yield Header()
        yield Static(self.render_board(), id="board")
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
            board_widget.update(self.render_board())
            if self.board.is_checkmate():
                status.update("Good job you checkmated your opponent!")
                self.index += 1
                if self.index < len(self.puzzles):
                    self.board = chess.Board(self.puzzles[self.index])
                    board_widget.update(self.render_board())
                    status.update(f"Checkmate! Puzzle {self.index + 1}/{len(self.puzzles)}:")
                else:
                    status.update("Congratulations! You solved all the puzzles!")
                    event.input.disabled = True
            else:
                status.update("That is not the correct move.")
                self.board.pop()
                board_widget.update(self.render_board())
        except ValueError:
            status.update("That is an illegal/invalid move.")

MyApp().run()