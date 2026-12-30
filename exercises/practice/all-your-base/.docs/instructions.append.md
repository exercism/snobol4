# Instructions append

## SNOBOL4 specifics

Your code in `all-your-base.sno` is run once for each test.
Before each run the test sets these variables:

- `INPUT.INPUTBASE`, the base of the given digits, an integer
- `INPUT.DIGITS`, the digits, a string of integers joined by `;`, such as `1;0;1`
- `INPUT.OUTPUTBASE`, the base to convert to, an integer

An empty list of digits is the null string.

Put in `RESULT` the digits in the output base, joined by `;`, with no leading zeros.
For the number zero, put the one digit `0`.

If the input is invalid, put one of these error messages in `RESULT` instead:

- `input base must be >= 2`
- `all digits must satisfy 0 <= d < input base`
- `output base must be >= 2`
