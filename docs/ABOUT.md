# About

SNOBOL4 is a language for working with text, and when it appeared nothing else came close.
It was designed at Bell Telephone Laboratories by Ralph Griswold, Ivan Polonsky, and David Farber, and released in 1967.

Pattern matching is the heart of SNOBOL4.
A pattern is a value: you build it from smaller patterns, store it in a variable, and pass it to a function.
Patterns backtrack, and they can call themselves, so they match nested text that no regular expression can, such as balanced parentheses:

```snobol4
        balanced  =  ('(' ARBNO(NOTANY('()') | *balanced) ')') . OUTPUT
        '(a(b)(b)a)'  ?  POS(0) balanced RPOS(0)
```

`. OUTPUT` prints each balanced group in the order its closing parenthesis is found, once the whole match succeeds:

```text
(b)
(b)
(a(b)(b)a)
```

The same idea splits a string into words, one per line, in a single statement:

```snobol4
        subject = "Don't stop -- well-known words, here!"
        subject ? POS(0) ARBNO(SPAN(&LCASE &UCASE "-'") . OUTPUT | NOTANY(&LCASE &UCASE "-'")) RPOS(0)
```

It prints:

```text
Don't
stop
--
well-known
words
here
```

In the 1960s most programs were written in FORTRAN, COBOL, or assembly language, with strings of a fixed size and every variable declared in advance.
SNOBOL4 swept that away.
Its strings have any length, a garbage collector reclaims their memory, nothing is declared, and values convert by themselves, so `'3' + 4` is `7`.

Every statement succeeds or fails, and its goto can depend on which one happened, so SNOBOL4 needs no `if` or `while`.

Almost nothing is fixed in advance.
While the program runs, it can name variables and labels with strings it computes, define functions and data types, bind operators to its own functions, and compile new SNOBOL4 code with `CODE` and `EVAL`.

SPITBOL, by Robert Dewar and Kenneth Belcher, was the first true compiler for SNOBOL4 and ran programs up to ten times faster.
Its successor, Macro SPITBOL, still runs today as SPITBOL x64.
Ralph Griswold went on to design Icon, a successor to SNOBOL4.
