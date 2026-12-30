# Instructions append

## SNOBOL4 specifics

Your code in `reverse-string.sno` is run once for each test.
Before each run the test sets these variables:

- `INPUT.VALUE`, the string to reverse

Put the reversed string in `RESULT`.
An empty string is the null string.

A CSNOBOL4 string is a string of bytes, and the value is UTF-8 text.
One test has characters of three bytes each: the characters change places, and the bytes of each character stay in their order.
`REVERSE` reverses the bytes.
