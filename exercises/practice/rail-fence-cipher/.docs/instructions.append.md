# Instructions append

## SNOBOL4 specifics

Your code in `rail-fence-cipher.sno` is run once for each test.
Before each run the test sets these variables:

- `INPUT.MSG`, the message to encode or decode
- `INPUT.RAILS`, the number of rails, an integer of 2 or more
- `PROPERTY`, either `encode` or `decode`

Put the encoded or decoded message in `RESULT`.
