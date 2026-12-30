# Instructions append

## SNOBOL4 specifics

Your code in `intergalactic-transmission.sno` is run once for each test.
Before each run the test sets these variables:

- `INPUT.MESSAGE`, the bytes of the message, each written as `0x` and two hexadecimal digits in small letters, joined by `;`, such as `0xc0;0x01`
- `PROPERTY`, either `transmitSequence` or `decodeMessage`

An empty message is the null string.

Put the bytes of the answer in `RESULT` in the same form, joined by `;`.

If the input is invalid, put this error message in `RESULT` instead:

- `wrong parity`
