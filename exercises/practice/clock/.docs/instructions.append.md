# Instructions append

## SNOBOL4 specifics

Your code in `clock.sno` is run once for each test.
Before each run the test sets these variables:

- `INPUT.HOUR`, the hour of the clock, an integer (for `create`, `add` and `subtract`)
- `INPUT.MINUTE`, the minute of the clock, an integer (for `create`, `add` and `subtract`)
- `INPUT.VALUE`, the minutes to add or to subtract, an integer (for `add` and `subtract`)
- `INPUT.CLOCK1.HOUR`, the hour of the first clock (for `equal`)
- `INPUT.CLOCK1.MINUTE`, the minute of the first clock (for `equal`)
- `INPUT.CLOCK2.HOUR`, the hour of the second clock (for `equal`)
- `INPUT.CLOCK2.MINUTE`, the minute of the second clock (for `equal`)
- `PROPERTY`, one of `create`, `add`, `subtract` or `equal`

For `create`, `add` and `subtract`, put the time in `RESULT`, as `08:00`.
For `equal`, put `1` in `RESULT` if the two clocks show the same time, and `0` if they do not.
Hours and minutes may be negative or larger than a day.
