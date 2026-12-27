# AI Teammate's setup command works on GitHub's runner

## Goal
AI Teammate's build step can install this project on GitHub's Ubuntu runner. Today `pip` stops on
`Cannot uninstall typing_extensions 4.15.0 ... installed by debian`.

## Done when
1. The `setup:` line in `.github/ai-teammate.yml` adds `--ignore-installed`, so pip doesn't try to remove Debian's packages.
2. The next AI Teammate build run for `json-output` gets past "Run the target's setup command".
3. Nothing else in the file changes.

## Files
- `.github/ai-teammate.yml` (protected): the setup line only.

## Not included
- Changes to the code, the tests, the evals or the other workflows.

## The way you chose
`--ignore-installed` installs the packages next to Debian's. Rejected: a virtual environment, because the agent's
user runs `python -m pytest` with the system Python.
