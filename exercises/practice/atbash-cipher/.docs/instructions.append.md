# Instructions append

## SNOBOL4 specifics

Your code in `atbash-cipher.sno` is run once for each test.
Before each run the test sets these variables:

- `INPUT.PHRASE`, the text to encode or decode
- `PROPERTY`, either `encode` or `decode`

Put the encoded or decoded text in `RESULT`.
Encoded text is in small letters, in groups of five separated by one blank, such as `gvhgr mt123 gvhgr mt`.
Decoded text has no blanks.
