# Instructions append

## SNOBOL4 specifics

Your code in `phone-number.sno` is run once for each test.
Before each run the test sets these variables:

- `INPUT.PHRASE`, the phone number as it was typed

Put in `RESULT` the ten digits of the number, such as `2234567890`.

If the input is invalid, put one of these error messages in `RESULT` instead:

- `must not be fewer than 10 digits`
- `11 digits must start with 1`
- `must not be greater than 11 digits`
- `letters not permitted`
- `punctuations not permitted`
- `area code cannot start with zero`
- `area code cannot start with one`
- `exchange code cannot start with zero`
- `exchange code cannot start with one`
