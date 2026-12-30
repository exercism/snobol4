# Instructions append

## SNOBOL4 specifics

Your code in `connect.sno` is run once for each test.
Before each run the test sets these variables:

- `INPUT.BOARD`, the rows of the board, joined by `;`, with the blanks that draw it as a parallelogram, as in `. O . .; O X X X;  O O O .`

Put the winner in `RESULT`, `X` or `O`, or the null string when nobody has won.
`O` plays from top to bottom and `X` from left to right.
