import json
from pathlib import Path

from agent.graph import main

CASES = json.loads((Path(__file__).resolve().parent.parent / "evals" / "cases.json").read_text(encoding="utf-8"))
QUESTION = {"question": "Which repo is this for?"}


def test_json_output_matches_every_eval_case(capsys):
    """Stricter than the eval floors on purpose: every case must route right. A case without a repo must get
    the question; its kind can't be checked, because a question has none."""
    for case in CASES:
        main(["--json", case["request"]])
        data = json.loads(capsys.readouterr().out)
        if case["repo"] == "":
            assert data == QUESTION, case["request"]
        else:
            assert (data["repo"], data["kind"]) == (case["repo"], case["kind"]), case["request"]
