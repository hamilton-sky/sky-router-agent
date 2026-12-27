"""The model that decides the route. FakeModel follows fixed rules, so the evals cost nothing and give the same
answer every time. A real model can take its place later: it only needs `route(text, pages)`."""

from pathlib import Path

PROMPT = Path(__file__).resolve().parent.parent / "prompts" / "route.md"
REPOS = {"baatra": ("listing", "admin", "search", "hebrew", "baatra"), "skywrights": ("check", "plan", "book", "skywrights"),
         "ai-teammate": ("teammate", "dispatch", "runner")}
KINDS = (
    ("debug", ("crash", "fails", "error", "broken", "flaky", "stack", "bug", "regression")),
    ("research", ("compare", "which", "evaluate", "options", "should we", "spike")),
    ("quick-fix", ("typo", "rename", "label", "wording", "color", "admin")),
)


class FakeModel:
    def route(self, text, pages):
        low = text.lower()
        repo = next((name for name, hints in REPOS.items() if any(hint in low for hint in hints)), "")
        kind = next((name for name, hints in KINDS if any(hint in low for hint in hints)), "plan-first")
        return {"repo": repo, "kind": kind, "pages": pages}
