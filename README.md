# sky-router-agent

A small LangGraph agent that routes a request: which repo, which kind of work (quick fix, plan first, debug,
research), which knowledge pages matter, and a brief for AI Teammate. If the repo isn't clear, it asks.

- `agent/`: the four steps (`graph.py`), the knowledge lookup and the model. `FakeModel` follows fixed rules, so the
  evals are free and repeatable. A real model can replace it later.
- `knowledge/`: made-up pages with tags. The agent only reads them. Changes go through a pull request.
- `evals/`: labelled requests and the scorer. `python evals/run.py` fails when a score is under its floor.

```
pip install -e '.[test]'
python -m pytest -q
python evals/run.py
python -m agent.graph "Fix the typo in the Hebrew label on the search page"
```

It is also the test repo for Skywrights' evidence checks: `ci.yml` always runs, `evals.yml` only when `agent/`,
`prompts/`, `knowledge/` or `evals/` change.

What it prints:

```
repo: baatra
kind: quick-fix
pages: hebrew-text, search-events
ask: Fix the typo in the Hebrew label on the search page
```
