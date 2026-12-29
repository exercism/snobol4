# Instructions append

## SNOBOL4 specifics

Your code in `book-store.sno` is run once for each test.
Before each run the test sets these variables:

- `INPUT.BASKET`, the books in the basket, each as the number of its title from 1 to 5, joined by `;`, such as `1;1;2;2;3;4`

An empty basket is the null string.

Put the lowest price in `RESULT`, in cents, as a number: one book costs `800`.
