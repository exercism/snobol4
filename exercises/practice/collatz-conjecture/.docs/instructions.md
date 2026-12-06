# Instructions

Given a positive integer, calculate how many steps it takes to reach `1` using
the Collatz rules:

- If the current number is even, divide it by `2`.
- If it is odd, multiply it by `3` and add `1`.

Count each application of a rule as one step. The starting number `1` takes
zero steps.

The conjecture is defined for positive integers. For an input of zero or less,
return the string `Only positive integers are allowed`.
