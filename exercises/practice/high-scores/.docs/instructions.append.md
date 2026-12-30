# Instructions append

## SNOBOL4 specifics

Your code in `high-scores.sno` is run once for each test.
Before each run the test sets these variables:

- `INPUT.SCORES`, the scores in the order they were made, a string of integers joined by `;`, such as `30;50;20;70`
- `PROPERTY`, what is asked for

Put in `RESULT`:

- for `scores`, `scoresAfterTopThree` and `scoresAfterBest`, the scores as they were given;
- for `latest`, `latestAfterTopThree` and `latestAfterBest`, the last score;
- for `personalBest`, the highest score;
- for `personalTopThree`, the three highest scores from the highest down, joined by `;`, or fewer when there are fewer scores.
