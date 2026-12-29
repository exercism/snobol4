# Instructions append

## SNOBOL4 specifics

Your code in `bottle-song.sno` is run once for each test.
Before each run the test sets these variables:

- `INPUT.STARTBOTTLES`, the number of bottles at the start, an integer from 1 to 10
- `INPUT.TAKEDOWN`, the number of verses to recite, an integer

Put the lines of those verses in `RESULT`, joined by `;`.
Between two verses there is an empty line, so one verse ends and the next begins with `;;`.
