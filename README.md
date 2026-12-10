# Exercism SNOBOL4 Track

[![configlet](https://github.com/exercism/snobol4/actions/workflows/configlet.yml/badge.svg)](https://github.com/exercism/snobol4/actions?query=workflow%3Aconfiglet) [![tests](https://github.com/exercism/snobol4/actions/workflows/test.yml/badge.svg)](https://github.com/exercism/snobol4/actions?query=workflow%3Atest)

Exercism exercises in SNOBOL4.

## Testing

The exercises run on [CSNOBOL4](https://www.regressive.org/snobol4/csnobol4/) 2.3.3, installed as `snobol4` on your `PATH` (see [docs/INSTALLATION.md](docs/INSTALLATION.md)).
To test the exercises, run `./bin/verify-exercises`.
This command will iterate over all exercises and check to see if their example implementation passes all the tests.

To run the tests of one exercise, put a solution in `<slug>.sno` and run `snobol4 test.sno` in the exercise's folder.
`snobol4 test.sno -list` lists the tests with their numbers, and `snobol4 test.sno 2 5` runs only tests 2 and 5.

### Track linting

[`configlet`](https://exercism.org/docs/building/configlet) is an Exercism-wide tool for working with tracks. You can download it by running:

```shell
$ ./bin/fetch-configlet
```

Run its [`lint` command](https://exercism.org/docs/building/configlet/lint) to verify if all exercises have all the necessary files and if config files are correct:

```shell
$ ./bin/configlet lint

The lint command is under development.
Please re-run this command regularly to see if your track passes the latest linting rules.

Basic linting finished successfully:
- config.json exists and is valid JSON
- config.json has these valid fields:
    language, slug, active, blurb, version, status, online_editor, key_features, tags
- Every concept has the required .md files
- Every concept has a valid links.json file
- Every concept has a valid .meta/config.json file
- Every concept exercise has the required .md files
- Every concept exercise has a valid .meta/config.json file
- Every practice exercise has the required .md files
- Every practice exercise has a valid .meta/config.json file
- Required track docs are present
- Required shared exercise docs are present
```

## Generating test.sno

Each exercise's `test.sno` is generated from the exercise's canonical data in [problem-specifications](https://github.com/exercism/problem-specifications):

```shell
$ bin/mktest.sno path/to/problem-specifications exercises/practice/<slug>
```

`bin/mktest.sno` runs on CSNOBOL4 (`snobol4` on your `PATH`), as `snobol4 -b -P 512k bin/mktest.sno ...`.
It leaves out the cases that `.meta/tests.toml` marks `include = false` and the cases that a later case reimplements.
`bin/mktest.py` is its Python 3 twin and writes the same file. `bin/mktest.r8`, which runs on R8, is the original generator.
