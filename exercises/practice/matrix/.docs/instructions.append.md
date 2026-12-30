# Instructions append

## SNOBOL4 specifics

Your code in `matrix.sno` is run once for each test.
Before each run the test sets these variables:

- `INPUT.STRING`, the matrix as text: the rows are separated by a line feed, `CHAR(10)`, and the numbers of a row by a blank
- `INPUT.INDEX`, the number of the row or column that is wanted, an integer: `1` for the first
- `PROPERTY`, either `row` or `column`

Put in `RESULT` the numbers of that row or column, joined by `;`, such as `3;4`.
