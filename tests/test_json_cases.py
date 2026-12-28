import json
from pathlib import Path

from agent.graph import main

CASES = json.loads((Path(__file__).resolve().parent.parent / "evals" / "cases.json").read_text(encoding="utf-8"))


def test_json_output_matches_the_text_brief_for_every_eval_case(capsys):
    for case in CASES:
        main(["--json", case["request"]])
        data = json.loads(capsys.readouterr().out)
        if "question" in data:
            continue
        assert data["repo"] == case["repo"]
        assert data["kind"] == case["kind"]
