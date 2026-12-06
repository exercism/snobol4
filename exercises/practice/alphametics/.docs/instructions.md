# Instructions

Solve an alphametics puzzle by replacing each letter with a digit.

Each letter must represent a different digit, and the leading digit of a
multi-digit number cannot be zero. Find the assignment that makes the sum
correct. If there is no valid assignment, return no solution.

For example, `SEND + MORE == MONEY` has the solution
`D=7;E=5;M=1;N=6;O=0;R=8;S=9;Y=2`.

Store the solution in `result` as semicolon-separated `LETTER=digit` pairs,
ordered alphabetically by letter. Use an empty string when no solution exists.
