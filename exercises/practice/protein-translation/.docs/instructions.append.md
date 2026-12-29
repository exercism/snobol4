# Instructions append

## SNOBOL4 specifics

Your code in `protein-translation.sno` is run once for each test.
Before each run the test sets these variables:

- `INPUT.STRAND`, the RNA strand

Put in `RESULT` the names of the proteins in order, joined by `;`, such as `Methionine;Phenylalanine`.
For no proteins, put the null string.

If the input is invalid, put this error message in `RESULT` instead:

- `Invalid codon`
