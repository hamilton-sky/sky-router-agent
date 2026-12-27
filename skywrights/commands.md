# Commands and rules of this repo

Agents read this before they plan or build. `skywrights check` reads the lines that start with a name and a colon.

Test: python -m pytest -q
Test workflow: ci.yml, evals.yml (agent/, prompts/, knowledge/, evals/, pyproject.toml)
Test file: python -m pytest -q {file}
Protected: knowledge/, evals/cases.json, evals/run.py
Reviewer: claude
Mode: block

- **Test** runs all tests from the top of the repo.
- **Test file** runs one test file. `{file}` stands for its name. Optional.
- **Test workflow** is the file in `.github/workflows/` that runs them on every pull request. Name more with commas. A
  file with folders in brackets is needed only when a file in them changes:
  `ci.yml, e2e.yml (web/), gvt-gate.yml (agent/, prompts/), security.yml (src/auth/)`. Folders that need your yes too go
  under **Protected**.
- **Protected** files change only when an approved plan names them.
- **Reviewer** is `claude` or `codex`, and a model after it if you like.
- **Mode** is `report`, which blocks nothing, or `block`.
