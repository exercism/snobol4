# Instructions append

## SNOBOL4 specifics

Your code in `anagram.sno` is run once for each test.
Before each run the test sets these variables:

- `INPUT.SUBJECT`, the word to find anagrams of
- `INPUT.CANDIDATES`, the candidate words, a string of words joined by `;`, such as `lemons;cherry;melons`

Put in `RESULT` the candidates that are anagrams of the subject, in the order they were given, joined by `;`.
For no anagrams, put the null string.

A CSNOBOL4 string is a string of bytes, and the words are UTF-8 text.
One test has a character of three bytes on each side, with the same bytes in another order: these are two different characters.
`REPLACE(word, &UCASE, &LCASE)` folds the case of the letters `A` to `Z` only.
