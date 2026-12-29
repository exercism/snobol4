# Instructions append

## SNOBOL4 specifics

Your code in `binary-search.sno` is run once for each test.
Before each run the test sets these variables:

- `INPUT.ARRAY`, the sorted list, a string of integers joined by `;`, such as `1;3;4;6;8;9;11`
- `INPUT.VALUE`, the value to find, an integer

An empty list is the null string.

Put in `RESULT` the place of the value in the list, as a number.
The first item is at place 0.

If the input is invalid, put this error message in `RESULT` instead:

- `value not in array`
