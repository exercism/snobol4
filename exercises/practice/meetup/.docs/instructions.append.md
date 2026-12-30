# Instructions append

## SNOBOL4 specifics

Your code in `meetup.sno` is run once for each test.
Before each run the test sets these variables:

- `INPUT.YEAR`, the year, an integer
- `INPUT.MONTH`, the month, an integer from 1 to 12
- `INPUT.WEEK`, one of `first`, `second`, `third`, `fourth`, `last` or `teenth`
- `INPUT.DAYOFWEEK`, the day of the week, from `Monday` to `Sunday`

Put the date of the meetup in `RESULT`, as `2013-05-13`.
CSNOBOL4 has no type for dates: work the day of the week out in integers.
