# Instructions append

## SNOBOL4 specifics

Your code in `flower-field.sno` is run once for each test.
Before each run the test sets these variables:

- `INPUT.GARDEN`, the rows of the garden, joined by `;`: a flower is `*` and an empty square is a blank, as in ` * ;   `

A garden with no rows is the null string.

Put the rows in `RESULT` in the same form, with each empty square that has flowers next to it replaced by their number, as in `1*1;111`.
