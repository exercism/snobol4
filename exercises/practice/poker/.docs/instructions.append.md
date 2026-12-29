# Instructions append

## SNOBOL4 specifics

Your code in `poker.sno` is run once for each test.
Before each run the test sets these variables:

- `INPUT.HANDS`, the hands, joined by `;`: a hand is five cards separated by blanks, such as `4S 5H 4C 8D 4H`

Put the winning hand in `RESULT`, written as it was given.
When several hands tie, put them all, in the order they were given, joined by `;`.
