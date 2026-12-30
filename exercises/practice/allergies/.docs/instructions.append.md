# Instructions append

## SNOBOL4 specifics

Your code in `allergies.sno` is run once for each test.
Before each run the test sets these variables:

- `INPUT.ITEM`, the name of one allergen, such as `peanuts` (only when `PROPERTY` is `allergicTo`)
- `INPUT.SCORE`, the allergy score, an integer
- `PROPERTY`, either `allergicTo` or `list`

For `allergicTo`, put `1` in `RESULT` if the score includes the item, and `0` if it does not.
For `list`, put in `RESULT` the allergens of the score, in the order of the table, joined by `;`, such as `eggs;peanuts`.
For no allergens, put the null string.
