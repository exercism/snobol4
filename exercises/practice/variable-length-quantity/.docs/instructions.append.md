# Instructions append

## SNOBOL4 specifics

Your code in `variable-length-quantity.sno` is run once for each test.
Before each run the test sets these variables:

- `INPUT.INTEGERS`, the numbers to encode, or the bytes to decode, a string of integers in decimal joined by `;`, such as `8192;1193046`
- `PROPERTY`, either `encode` or `decode`

Put in `RESULT` the bytes, or the decoded numbers, in decimal, joined by `;`, such as `192;0`.
The tests write `64` where the instructions write `0x40`.

If the input is invalid, put this error message in `RESULT` instead:

- `incomplete sequence`
