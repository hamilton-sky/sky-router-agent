# More words for the kind of work

## Goal
"bug" and "regression" route to debug, and "spike" routes to research.

## Done when
1. `python -m pytest -q tests/test_graph.py` passes, with a test for "bug", "regression" and "spike".
2. `python evals/run.py` still meets every floor.
3. A request without any of these words still routes to plan-first.

## Files
- `agent/model.py`: the new words.
- `tests/test_graph.py`: the new tests.

## Not included
- New repos or new knowledge pages.

## The way you chose
Add the words to `KINDS`. Rejected: a second model step, because three words don't need one.
4. Also a test for "hotfix".
