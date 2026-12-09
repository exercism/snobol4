# Instructions append

## SNOBOL4 specifics

Your code in `series.sno` is run once for each test.
Before each run the test sets these variables:

- `INPUT.SERIES`, the string of digits
- `INPUT.SLICELENGTH`, the length of each slice
- `PROPERTY`, the name of the property being tested

Put in `RESULT` the slices in order, joined by `;`.

If the input is invalid, put one of these error messages in `RESULT` instead:

- `series cannot be empty`
- `slice length cannot be negative`
- `slice length cannot be zero`
- `slice length cannot be greater than series length`
