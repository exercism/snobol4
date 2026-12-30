# Instructions append

## SNOBOL4 specifics

Your code in `state-of-tic-tac-toe.sno` is run once for each test.
Before each run the test sets these variables:

- `INPUT.BOARD`, the three rows of the board, joined by `;`, such as `XOO;X  ;X  `: an empty square is a blank

Put one of `win`, `draw` or `ongoing` in `RESULT`.

If the input is invalid, put one of these error messages in `RESULT` instead:

- `Wrong turn order: X went twice`
- `Wrong turn order: O started`
- `Impossible board: game should have ended after the game was won`
