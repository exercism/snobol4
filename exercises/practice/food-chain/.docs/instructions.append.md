# Instructions append

## SNOBOL4 specifics

Your code in `food-chain.sno` is run once for each test.
Before each run the test sets these variables:

- `INPUT.STARTVERSE`, the first verse to recite, an integer from 1 to 8
- `INPUT.ENDVERSE`, the last verse to recite, an integer

Put the lines of those verses in `RESULT`, joined by `;`.
Between two verses there is an empty line, so one verse ends and the next begins with `;;`.
