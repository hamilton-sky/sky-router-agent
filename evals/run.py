"""Runs every case in cases.json through the agent and scores the route. Exits 1 when a score is under its floor.
This is the stand-in for an evals gate such as GVT: the workflow ends only after the evals ended, and fails on bad
results."""

import json
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from agent.graph import run  # noqa: E402

FLOORS = {"repo": 0.5, "kind": 0.5, "pages": 0.5}


def score(cases):
    hits = {key: 0 for key in FLOORS}
    misses = []
    for case in cases:
        got = run(case["request"])
        route = got["route"]
        checks = {"repo": route["repo"] == case["repo"], "kind": route["kind"] == case["kind"],
                  "pages": route["pages"][:1] == case["pages"][:1]}
        for key, ok in checks.items():
            hits[key] += ok
            if not ok:
                misses.append(f"{key}: {case['request']!r} got {route[key]!r}, wanted {case[key]!r}")
    return {key: hits[key] / len(cases) for key in hits}, misses


def main():
    cases = json.loads((Path(__file__).parent / "cases.json").read_text(encoding="utf-8"))
    scores, misses = score(cases)
    lines = [f"{key}: {value:.0%} (floor {FLOORS[key]:.0%})" for key, value in scores.items()] + misses
    print("\n".join(lines))
    if os.environ.get("GITHUB_STEP_SUMMARY"):
        Path(os.environ["GITHUB_STEP_SUMMARY"]).write_text("## Evals\n\n" + "\n".join(f"- {line}" for line in lines))
    return 1 if any(scores[key] < floor for key, floor in FLOORS.items()) else 0


if __name__ == "__main__":
    sys.exit(main())
