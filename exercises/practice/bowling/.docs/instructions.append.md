# Instructions append

## SNOBOL4 specifics

Your code in `bowling.sno` is run once for each test.
Before each run the test sets these variables:

- `INPUT.PREVIOUSROLLS`, the rolls made so far, a string of integers joined by `;`, such as `3;6;10`
- `INPUT.ROLL`, one more roll, an integer (only when `PROPERTY` is `roll`)
- `PROPERTY`, either `score` or `roll`

No rolls so far is the null string.

For `score`, put the score of the game in `RESULT`, as a number.
For `roll`, every test makes a roll that is not allowed: put the error message in `RESULT`.

If the input is invalid, put one of these error messages in `RESULT` instead:

- `Negative roll is invalid`
- `Pin count exceeds pins on the lane`
- `Score cannot be taken until the end of the game`
- `Cannot roll after game is over`
