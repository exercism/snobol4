# Instructions append

## SNOBOL4 specifics

Your code in `change.sno` is run once for each test.
Before each run the test sets these variables:

- `INPUT.COINS`, the values of the coins in ascending order, a string of integers joined by `;`, such as `1;5;10;25`
- `INPUT.TARGET`, the amount of change to make, an integer

Put in `RESULT` the coins to hand over, in ascending order, joined by `;`, such as `4;4;4;5;5;5`.
For no coins, put the null string.

If the input is invalid, put one of these error messages in `RESULT` instead:

- `can't make target with given coins`
- `target can't be negative`
