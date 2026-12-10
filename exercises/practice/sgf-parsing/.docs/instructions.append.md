# Instructions append

## SNOBOL4 specifics

Your code in `sgf-parsing.sno` is run once for each test.
Before each run the test sets these variables:

- `INPUT.ENCODED`, the SGF text
- `PROPERTY`, the name of the property being tested

Put in `RESULT` the tree written as a string:

- each node is `(`, then its properties, then its children, then `)`
- each property is its name followed by each of its values in `[` and `]`, in the order they appear
- values are written after escapes and whitespace are resolved, with nothing escaped

So `(;A[B](;B[C])(;C[D]))` gives `(A[B](B[C])(C[D]))`, and `(;A[x][y];B[\]])` gives `(A[x][y](B[]]))`.

If the input is invalid, put one of these error messages in `RESULT` instead:

- `tree missing`
- `tree with no nodes`
- `properties without delimiter`
- `property must be in uppercase`
