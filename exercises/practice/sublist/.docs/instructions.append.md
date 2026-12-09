# Instructions append

## SNOBOL4 specifics

Your code in `sublist.sno` is run once for each test.
Before each run the test sets these variables:

- `INPUT.LISTONE`, the first list
- `INPUT.LISTTWO`, the second list

Each list is a string of integers joined by `;`, such as `1;2;3`.
An empty list is the null string.

Put in `RESULT` one of `equal`, `sublist`, `superlist` or `unequal`.
