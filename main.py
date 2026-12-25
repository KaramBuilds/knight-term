import chess

from textual.app import App, ComposeResult
from textual.widgets import Header, Footer, Static, Input
from textual.screen import Screen

class StartScreen(Screen):
    def compose(self) -> ComposeResult:
        yield Static(r"""                                         
                                         
               +*:                       
              --  *-                     
             +=      .-#*.               
           -+            .+*             
          .*   ***         .++           
          *                 ::*          
        .*           :      .:-=         
       *=          =*.       ::*.        
      +      :. .*= *.      .::+.        
      =+    -*.   .*.       :::=:        
         -**.   =*         ::::+.        
              -*         .:::::*         
             +-         .:::::=:         
            +*###*==---==+*#***.         
          *.                    *        
         :=                      *       
         :+----------------------*       
                                         
                                         
""")
        yield Static("Use hint/h for a hint, solve/s to get the answer, n for next puzzle, q/quit to close the program")
        yield Static("Press enter to start (or q to quit)")
    def on_key(self, event) -> None:
        if event.key == "enter":
            self.app.pop_screen()
        elif event.key == "q":
            self.app.exit()

class MyApp(App):
    def on_mount(self) -> None:
        self.push_screen(StartScreen())
    def __init__(self):
        super().__init__()
        self.puzzle_solved = False
        self.puzzles = {
            "6k1/5ppp/8/8/8/8/5PPP/3R2K1 w - - 0 1" : "Rd8#",
            "r1bqk2r/pppp1ppp/2n2n2/2b1p2Q/2B1P3/8/PPPP1PPP/RNB1K1NR w KQkq - 0 1" : "Qxf7#",
            "1r6/1p3p2/1P1R2pn/1rPpk3/p5P1/P3PP2/8/3R2K1 w - - 0 34" : "R1d5#",
            "6k1/5ppp/8/8/8/5Q2/5PPP/6K1 w - - 0 1" : "Qa8#",
            "r3rB1k/q4Qpp/p3p3/3pP3/1Pn3PP/8/8/3R1R1K w - - 6 30" : "Bxg7#",
            "6r1/pppQ4/3p1k1n/3Pp3/PPq1P3/8/6R1/7K w - - 0 37" : "Qe6#",
            "r2qkb1r/1pp1pppp/p1n2n2/6N1/2B2B2/2N2b2/PPP2PPP/2KR3R w kq - 0 11" : "Bxf7#",
            "r1b1nk1r/3n1P2/p1pN3p/2P5/8/P5RP/5P1P/1B4K1 w - - 0 37" : "fxe8=Q#"

        }
        self.fens = list(self.puzzles.keys())
        self.hint_square = None


        self.index = 0
        self.board = chess.Board(self.fens[self.index])
    def render_board(self) -> str:
        pieces = {
            "K": "♔", "Q": "♕", "R": "♖", "B": "♗", "N": "♘", "P": "♙",
            "k": "♚", "q": "♛", "r": "♜", "b": "♝", "n": "♞", "p": "♟",
        }
        if self.board.move_stack:
            last_move = self.board.move_stack[-1]
        else:
            last_move = None
        lines = []
        for rank in range(7, -1, -1):
            row = f"[dim] {rank + 1} [/]"
            for file in range(8):
                piece = self.board.piece_at(chess.square(file, rank))
                square = chess.square(file, rank)
                symbol = pieces[piece.symbol()] if piece else " "
                bg = "#eeeed2" if (rank + file) % 2 == 1 else "#769656"
                if last_move is not None:
                    if square == last_move.from_square or square == last_move.to_square:
                        bg = "#fcba03"
                elif self.hint_square is not None and square == self.hint_square:
                    bg = "cyan"
                row += f"[bold #111111 on {bg}] {symbol} [/]"
            lines.append(row)
        lines.append("[dim]    a  b  c  d  e  f  g  h [/]")
        return "\n".join(lines)

    def get_hint_square(self):
        fen = self.fens[self.index]
        san = self.puzzles[fen]
        temp_board = chess.Board(fen)
        move = temp_board.parse_san(san)
        return move.from_square
         

    def compose(self) -> ComposeResult:
        yield Header()
        yield Static(self.render_board(), id="board")
        yield Static(f"Play checkmate in one move ({self.index + 1}/{len(self.fens)}):", id="status")
        yield Input(placeholder="Enter move...")
        yield Footer()

    def on_input_submitted(self, event: Input.Submitted) -> None:
        move = event.value.strip()
        command = move.lower()
        event.input.value = ""
        if not command:
            return
        if command in ("quit", "exit", "q"): self.exit(); return
        status = self.query_one("#status", Static)
        board_widget = self.query_one("#board", Static)
        if command in ("hint", "h"):
            self.hint_square = self.get_hint_square()
            board_widget.update(self.render_board())
            status.update("Hint: piece highlighted in cyan. Press s for solution")
            return
        if self.puzzle_solved:
            if command == "n":
                self.index += 1
                if self.index < len(self.fens):
                    self.board = chess.Board(self.fens[self.index])
                    self.hint_square = None
                    self.puzzle_solved = False
                    board_widget.update(self.render_board())
                    status.update(f"Play checkmate in one move ({self.index + 1}/{len(self.fens)}):")
                else:
                    status.update("You solved all puzzles!")
                    event.input.disabled = True
            else:
                status.update("Type n to continue")
            return
        if command in ("solve" , "s"):
            fen = self.fens[self.index]
            san = self.puzzles[fen]
            self.board.push_san(san)
            self.hint_square = None
            self.puzzle_solved = True
            status.update(f"Solved: {san}. Press n to continue.")
            board_widget.update(self.render_board())
            return
        try:
            self.board.push_san(move)
            board_widget.update(self.render_board())
            if self.board.is_checkmate():
                self.hint_square = None
                self.puzzle_solved = True
                if self.index + 1 >= len(self.fens):
                    status.update("You solved all puzzles! Type q to quit.")
                    self.query_one(Input).disabled = True
                else:
                    status.update("Correct! Press n to proceed to the next puzzle.")

            else:
                status.update("That is not the correct move.")
                self.board.pop()
                board_widget.update(self.render_board())
        except ValueError:
            status.update("That is an illegal/invalid move.")

MyApp().run()