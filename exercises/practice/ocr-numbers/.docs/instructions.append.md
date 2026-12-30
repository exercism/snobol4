# Instructions append

## SNOBOL4 specifics

Your code in `ocr-numbers.sno` is run once for each test.
Before each run the test sets these variables:

- `INPUT.ROWS`, the rows of the picture, joined by `;`, such as ` _ ;| |;|_|;   ` for a zero

Put the digits in `RESULT`, with `?` for a shape that is no digit, and a comma between the numbers of two lines, as in `123,456,789`.

If the input is invalid, put one of these error messages in `RESULT` instead:

- `Number of input lines is not a multiple of four`
- `Number of input columns is not a multiple of three`
