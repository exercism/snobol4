# Instructions append

## SNOBOL4 specifics

Your code in `tournament.sno` is run once for each test.
Before each run the test sets these variables:

- `INPUT.ROWS`, the results of the matches, joined by `;`

Each match is three fields, the two teams and the outcome for the first team, and the fields are separated by `;` too.
So `Allegoric Alaskans;Blithering Badgers;win;Devastating Donkeys;Allegoric Alaskans;loss` is two matches.
No matches is the null string.

Put the lines of the table in `RESULT`, the header line first, joined by `;`.
