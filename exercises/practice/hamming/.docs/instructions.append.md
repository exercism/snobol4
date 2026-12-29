# Instructions append

## SNOBOL4 specifics

Your code in `hamming.sno` is run once for each test.
Before each run the test sets these variables:

- `INPUT.STRAND1`, the first DNA strand
- `INPUT.STRAND2`, the second DNA strand

Put the Hamming distance in `RESULT`, as a number.
An empty strand is the null string.

If the input is invalid, put this error message in `RESULT` instead:

- `strands must be of equal length`
