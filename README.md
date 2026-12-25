# Knight Term

A terminal chess puzzle-solving game built with Python and Textual, featuring checkmate-in-one puzzles rendered directly in your terminal.

## How to Run

1. Clone this repository:
```bash
git clone https://github.com/KaramBuilds/knight-term
cd knight-term
```

2. Install dependencies:
```bash
pip install chess textual
```

3. Start the app:
```bash
python main.py
```

## How to Play & Controls
- **Type a move (e.g., `Rd8` or `Qxf7`) + `Enter`:** Submit your checkmate-in-one move in Standard Algebraic Notation (SAN).
- **`n` + `Enter`:** Advance to the next puzzle after solving one.
- Type "hint" or "h" to get a hint, to highlight the piece you must move for checkmate in cyan.
- Type "s" or "solve" to get the answer
- Type "q" or "quit" to exit the app