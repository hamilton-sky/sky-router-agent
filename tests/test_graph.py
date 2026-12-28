import json
import os
import subprocess
import sys
from pathlib import Path

from agent import knowledge
from agent.graph import run
from agent.model import FakeModel


def test_a_clear_request_gets_a_brief():
    result = run("Fix the typo in the Hebrew label on the search page")
    assert result["brief"].startswith("repo: baatra\nkind: quick-fix\npages: hebrew-text")


def test_an_unclear_request_gets_a_question():
    assert run("Make it faster")["question"] == "Which repo is this for?"


def test_knowledge_pages_are_ranked_by_matching_tags():
    assert knowledge.relevant("admin approve listing")[0] == "admin-pages"
    assert knowledge.relevant("nothing that matches") == []


def test_at_most_three_pages():
    assert len(knowledge.relevant("admin hebrew search plan flaky teammate")) == 3


def test_a_failure_is_debug_even_with_a_feature_word():
    assert FakeModel().route("the plan check crashes", [])["kind"] == "debug"


def test_an_outage_is_debug():
    route = run("Search outage in baatra")["route"]
    assert route == {"repo": "baatra", "kind": "debug", "pages": ["search-events"]}


TYPO = "Fix the typo in the Hebrew label on the search page"
QUESTION = "Which repo is this for?"


def command(*args, encoding="utf-8"):
    """Run the real command. Returns what it printed; it must exit 0."""
    done = subprocess.run(
        [sys.executable, "-m", "agent.graph", *args],
        cwd=Path(__file__).resolve().parent.parent,
        env={**os.environ, "PYTHONIOENCODING": encoding},
        capture_output=True,
        encoding=encoding,
    )
    assert done.returncode == 0, done.stderr
    return done.stdout


def test_json_prints_the_brief_as_one_line():
    out = command("--json", TYPO)
    assert out.endswith("\n") and out.count("\n") == 1
    assert json.loads(out) == {
        "repo": "baatra", "kind": "quick-fix", "pages": ["hebrew-text", "search-events"], "ask": TYPO,
    }


def test_without_json_the_text_brief_is_unchanged():
    assert command(TYPO) == f"repo: baatra\nkind: quick-fix\npages: hebrew-text, search-events\nask: {TYPO}\n"


def test_no_matching_page_is_an_empty_list_in_json():
    assert json.loads(command("--json", "Add a dashboard to baatra"))["pages"] == []
    assert "\npages: none\n" in command("Add a dashboard to baatra")


def test_an_empty_or_unclear_request_prints_the_question():
    assert json.loads(command("--json")) == {"question": QUESTION}
    assert json.loads(command("--json", "Make it faster")) == {"question": QUESTION}
    assert command() == QUESTION + "\n"
    assert command("Make it faster") == QUESTION + "\n"


def test_the_json_flag_is_not_part_of_the_request():
    words = "Add a dashboard to baatra".split()
    assert json.loads(command("--json", *words))["ask"] == "Add a dashboard to baatra"
    assert json.loads(command(*words, "--json"))["ask"] == "Add a dashboard to baatra"


def test_json_inside_a_quoted_request_is_kept_as_text():
    out = command("Add --json to baatra")
    assert out.startswith("repo: baatra\n") and out.endswith("\nask: Add --json to baatra\n")


def test_json_works_when_the_output_is_ascii_only():
    ask = 'תקן "baatra"'
    assert json.loads(command("--json", ask, encoding="ascii"))["ask"] == ask
