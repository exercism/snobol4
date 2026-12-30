# Instructions append

## SNOBOL4 specifics

Your code in `crypto-square.sno` is run once for each test.
Before each run the test sets these variables:

- `INPUT.PLAINTEXT`, the text to encode

Put the encoded text in `RESULT`: the chunks separated by one blank, each chunk filled up with trailing blanks, such as `clu hlt io `.
For a text with no letters or digits, put the null string.
