# Instructions append

## SNOBOL4 specifics

Your code in `largest-series-product.sno` is run once for each test.
Before each run the test sets these variables:

- `INPUT.DIGITS`, the string of digits
- `INPUT.SPAN`, the number of digits in each series
- `PROPERTY`, the name of the property being tested

Put in `RESULT` the largest product, as a number.

If the input is invalid, put one of these error messages in `RESULT` instead:

- `span must not be negative`
- `span must not exceed string length`
- `digits input must only contain digits`
