# Instructions append

## SNOBOL4 specifics

Your code in `micro-blog.sno` is run once for each test.
Before each run the test sets these variables:

- `INPUT.PHRASE`, the post, encoded in UTF-8

Put in `RESULT` the first five characters of the post, or the whole post if it is shorter.

SNOBOL4 strings are strings of bytes, so `SIZE` and `LEN` count bytes, not characters.
In UTF-8 a character is one to four bytes long.
