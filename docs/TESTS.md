# Tests

Each exercise has a test program, `test.sno`.
It reads your solution file, compiles it with `CODE`, and runs it once for each test case.

Before each run, the test program sets the variables your solution reads: those whose names start with `INPUT.`, such as `INPUT.YEAR`, and `PROPERTY`, the name of the property being tested.
Your solution leaves its answer in `RESULT`.
The stub of each exercise shows the input variables it uses.

## Running the tests

From the exercise's folder, run:

```shell
snobol4 test.sno
```

The program prints one line per test, ending in `... OK` or `... FAIL`, and then a summary such as `9 tests. 9 passes, 0 failures.`.
Its exit status is the number of failures.

To run only some tests, give their numbers:

```shell
snobol4 test.sno 2 5 7
```

To list the tests and their numbers:

```shell
snobol4 test.sno -list
```

## Running your solution by itself

The first line of each stub reads the input from the keyboard when you run the solution by itself:

```snobol4
 INPUT.YEAR = IDENT(DESCRIPTION) INPUT
```

The test program sets `DESCRIPTION`, so during the tests `IDENT` fails and the line does nothing.
To see your answer when you run `snobol4 leap.sno` and type a year, add `OUTPUT = RESULT` just before the `END` line.

## Writing your solution

- Keep your whole solution above the `END` line of the solution file.
- Do not jump to `END` from your solution.
  Let it run off its last statement, or jump to a label of your own placed just before `END`.
- Comment lines, which start with `*`, and continuation lines, which start with `+` or `.`, work as in any SNOBOL4 program.
- Variables keep their values from one test to the next, so set every variable before you use it.
