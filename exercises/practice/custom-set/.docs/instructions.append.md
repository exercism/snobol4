# Instructions append

## SNOBOL4 specifics

Your code in `custom-set.sno` is run once for each test.
Before each run the test sets these variables:

- `INPUT.SET`, the set, a string of integers joined by `;` (for `empty`, `contains` and `add`)
- `INPUT.ELEMENT`, the element to look for or to add, an integer (for `contains` and `add`)
- `INPUT.SET1`, the first set (for the operations on two sets)
- `INPUT.SET2`, the second set (for the operations on two sets)
- `PROPERTY`, one of `empty`, `contains`, `subset`, `disjoint`, `equal`, `add`, `intersection`, `difference` or `union`

A set arrives as a list: its elements are in any order and may be repeated, and an empty set is the null string.

For `empty`, `contains`, `subset`, `disjoint` and `equal`, put `1` or `0` in `RESULT`.
For `subset`, the question is whether the first set is a subset of the second.
For `add`, `intersection`, `difference` and `union`, put the elements of the new set in `RESULT`, in ascending order, joined by `;`, such as `1;2;3`.
An empty set is the null string.
