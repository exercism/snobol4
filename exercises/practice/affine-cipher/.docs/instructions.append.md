# Instructions append

## SNOBOL4 specifics

Your code in `affine-cipher.sno` is run once for each test.
Before each run the test sets these variables:

- `INPUT.PHRASE`, the text to encode or decode
- `INPUT.KEY.A` and `INPUT.KEY.B`, the two parts of the key, integers
- `PROPERTY`, either `encode` or `decode`

Put the encoded or decoded text in `RESULT`.

If `a` and `m` are not coprime, put the error message `a and m must be coprime.` in `RESULT` instead.
