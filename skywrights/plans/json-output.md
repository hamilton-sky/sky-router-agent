# Print the brief as JSON

## Goal
A script can run `python -m agent.graph --json "REQUEST"` and read the brief as one JSON object.

## Done when
Lines 1 to 6 are tests in `tests/test_graph.py`; run them with `python -m pytest -q tests/test_graph.py`.

1. `python -m agent.graph --json "Fix the typo in the Hebrew label on the search page"`, run as a real command, exits 0 and prints one line that parses to exactly `{"repo": "baatra", "kind": "quick-fix", "pages": ["hebrew-text", "search-events"], "ask": "Fix the typo in the Hebrew label on the search page"}`.
2. Must still work: the same command without `--json` prints exactly these four lines, as today: `repo: baatra`, `kind: quick-fix`, `pages: hebrew-text, search-events`, `ask: Fix the typo in the Hebrew label on the search page`.
3. First value: `--json "Add a dashboard to baatra"`, which matches no page, gives `"pages": []`, not `"none"`. Without `--json` it still prints `pages: none`.
4. Empty or unclear input: `--json` alone and `--json "Make it faster"` both print `{"question": "Which repo is this for?"}` and exit 0. Without `--json` both still print the plain question.
5. The flag is not part of the request: `--json Add a dashboard to baatra` and `Add a dashboard to baatra --json` both give `"ask": "Add a dashboard to baatra"`. Inside one quoted argument, as in `"Add --json to baatra"`, the text is kept and the output is the text lines.
6. Failure halfway: with `PYTHONIOENCODING=ascii`, `--json 'תקן "baatra"'` exits 0 and prints JSON that parses back to the same `ask`, Hebrew and quotes included. (Today's text output stops with a `UnicodeEncodeError` there; that stays.)
7. `python -m pytest -q` passes with the five existing tests unchanged, and `python evals/run.py` still meets every floor.

## Files
- `agent/graph.py`: a `main(args)` function takes out `--json`, runs the request and prints JSON or today's text; the `__main__` block calls it. The graph steps and `run()` stay as they are.
- `tests/test_graph.py`: new tests for lines 1 to 6; no existing test changes.
- `README.md`: one example command with `--json`.

## Not included
- Changes to the text output, the routing, the prompt, the knowledge pages or the evals.
- Other options, such as `--help` or an error for an unknown option: other words that start with `-` stay part of the request, as today.
- An error in JSON form: if the program crashes, it still prints a traceback on stderr and exits 1, as today.
- Old page, at the same time, one event, edit after create, every key: each run is one command that stores nothing and has no screen, sorting or filter.

## The way you chose
Build the object from the values `run()` already returns: `route` (repo, kind, pages) and `request` (the ask). Print it with `json.dumps` and its default escaping, so it works in any terminal encoding. Look for an argument that is exactly `--json`.

Rejected: parsing the text brief back into fields, because `pages: none` and the commas would have to be guessed back. Also rejected: `argparse`, because it would refuse requests with words that start with `-`, which work today.

Assumptions, because nobody could be asked:
- **Assumption:** when the repo isn't clear there is no brief, so `--json` prints `{"question": "..."}` and exits 0, like today's exit code. A reader tells the two apart by the key.
- **Assumption:** `pages` is a list, and empty when no page matches.
- **Assumption:** `ask` is the request with repeated spaces collapsed, the same as in the text brief.
- **Assumption:** `--json` counts anywhere among the arguments. An unquoted `--json` was part of the request until now.
- **Assumption:** Hebrew is printed as `\u` escapes. Any JSON reader turns them back into the same text.
