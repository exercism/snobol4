# Instructions append

## SNOBOL4 specifics

Your code in `resistor-color.sno` is run once for each test.
Before each run the test sets these variables:

- `INPUT.COLOR`, the name of a color, such as `orange` (only when `PROPERTY` is `colorCode`)
- `PROPERTY`, either `colorCode` or `colors`

For `colorCode`, put the number of the color in `RESULT`.
For `colors`, put in `RESULT` the names of all the colors in order, joined by `;`.
