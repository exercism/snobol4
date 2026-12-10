# SNOBOL4 track launch readiness

## Assessment

This repository is not ready to be opened to Exercism students yet. The track
is explicitly inactive (`active: false`), its public-facing documentation and
syntax snippet are unfinished, and its test workflow is still a scaffold.
`bin/configlet.exe lint` currently passes its basic checks, but configlet itself
warns that linting is under development; that result is not a launch approval.

## Work to do

### 1. Finish student-facing content

- Replace the TODO content in `docs/ABOUT.md`, `docs/INSTALLATION.md`,
  `docs/LEARNING.md`, `docs/RESOURCES.md`, and `docs/TESTS.md`.
- Replace `TODO: add snippet` in `docs/SNIPPET.txt` with a short, representative
  SNOBOL4 sample. Verify the existing `docs/SIGN_UP_SNIPPET.txt` is valid and
  suitable for the sign-up page.
- In the installation and tests docs, explain the required SNOBOL4 runtime,
  supported platforms, how to get an exercise, and how to run its tests.

### 2. Make testing reproducible

- `README.md` tells contributors to run `./bin/test`, but there is no
  `bin/test`. The available `bin/verify-exercises` script invokes `snobol4`,
  which is not installed in this review environment.
- `.github/workflows/test.yml` still contains template placeholders for the
  track name, runner image, setup action, and dependency installation. Replace
  it with a working workflow that installs a supported SNOBOL4 implementation
  and runs every exercise exemplar against its tests.
- Document one working local test command and make the README and CI use the
  same command. Verify this on the platforms the track claims to support.

### 3. Decide the track's teaching model and tooling scope

- The repository has 11 practice exercises and no concept exercises. Every
  practice exercise currently has empty `practices` and `prerequisites` lists.
  Decide with Exercism maintainers whether this is acceptable as a
  practice-only track. If the track is intended to teach a syllabus, define
  the concepts and concept exercises, then connect the practice exercises to
  them. Keep `status.concept_exercises` false until those exercises exist.
- `status.test_runner`, `status.representer`, and `status.analyzer` are all
  false. Decide which services will be supported. A website-integrated test
  runner requires its own implementation and deployment; do not turn on the
  flag until it is working. Representer and analyzer support can be evaluated
  separately and should only be enabled when implemented.

### 4. Validate the exercise set and release path

- Check the 11 exercise specifications, instructions, starter files, tests,
  exemplars, and metadata against current Exercism problem specifications.
  Run each exemplar with the real SNOBOL4 runtime and confirm expected edge
  cases; configlet lint does not prove the solutions or tests behave correctly.
- Confirm the GitHub checks are green and the contribution/maintenance
  ownership and support plan are clear.
- Ask the Exercism track maintainers to review launch readiness and confirm any
  central track/tooling setup required. Only then should the track be activated
  and its exercises made publicly available.

## Checks run

- `bin/configlet.exe lint` — passed its current basic checks (with the
  under-development warning described above).
- SNOBOL4 runtime availability — not available in this environment, so
  exemplar execution could not be verified.

## Exercism references

- [Building tracks](https://exercism.org/docs/building/tracks)
- [Track docs](https://exercism.org/docs/building/tracks/docs)
- [Track configuration](https://exercism.org/docs/building/tracks/config-json)
- [Concept exercises](https://exercism.org/docs/building/tracks/concept-exercises)
- [Test runners](https://exercism.org/docs/building/tooling/test-runners)
- [Representers](https://exercism.org/docs/building/tooling/representers)
- [Analyzers](https://exercism.org/docs/building/tooling/analyzers)
