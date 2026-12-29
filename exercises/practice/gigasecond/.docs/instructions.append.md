# Instructions append

## SNOBOL4 specifics

Your code in `gigasecond.sno` is run once for each test.
Before each run the test sets these variables:

- `INPUT.MOMENT`, the starting moment, either a date such as `2011-04-25` or a date and a time such as `2015-01-24T22:00:00`

A date with no time is the start of that day.

Put in `RESULT` the moment one gigasecond later, always with its time, such as `2043-01-01T01:46:40`.
CSNOBOL4 has no type for dates: work the days out in integers.
