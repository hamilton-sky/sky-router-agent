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


def test_bug_and_regression_are_debug():
    assert FakeModel().route("a bug in the admin page", [])["kind"] == "debug"
    assert FakeModel().route("a regression in search", [])["kind"] == "debug"
    assert FakeModel().route("KeyError in the admin listing", [])["kind"] == "debug"


def test_spike_is_research():
    assert FakeModel().route("a spike on ranking", [])["kind"] == "research"


def test_no_kind_word_is_still_plan_first():
    assert FakeModel().route("add a page", [])["kind"] == "plan-first"
    assert FakeModel().route("Add a debug page to the admin area", [])["kind"] == "plan-first"
