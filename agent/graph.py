"""Four steps: read the request, look in the knowledge pages, route it, write a brief or ask a question."""

import json
import sys
from typing import TypedDict

from langgraph.graph import END, StateGraph

from agent import knowledge
from agent.model import FakeModel


class State(TypedDict, total=False):
    request: str
    pages: list
    route: dict
    brief: str
    question: str


def read(state):
    return {"request": " ".join(state["request"].split())}


def look(state):
    return {"pages": knowledge.relevant(state["request"])}


def build(model):
    def route(state):
        return {"route": model.route(state["request"], state["pages"])}

    def answer(state):
        route = state["route"]
        if not route["repo"]:
            return {"question": "Which repo is this for?"}
        pages = ", ".join(route["pages"]) or "none"
        return {"brief": f"repo: {route['repo']}\nkind: {route['kind']}\npages: {pages}\nask: {state['request']}"}

    graph = StateGraph(State)
    for name, step in (("read", read), ("look", look), ("route", route), ("answer", answer)):
        graph.add_node(name, step)
    graph.set_entry_point("read")
    graph.add_edge("read", "look")
    graph.add_edge("look", "route")
    graph.add_edge("route", "answer")
    graph.add_edge("answer", END)
    return graph.compile()


def run(request, model=None):
    return build(model or FakeModel()).invoke({"request": request})


def main(args):
    result = run(" ".join(arg for arg in args if arg != "--json"))
    if "--json" not in args:
        print(result.get("brief") or result["question"])
    elif "brief" in result:
        route = result["route"]
        brief = {"repo": route["repo"], "kind": route["kind"], "pages": route["pages"], "ask": result["request"]}
        print(json.dumps(brief))
    else:
        print(json.dumps({"question": result["question"]}))


if __name__ == "__main__":
    main(sys.argv[1:])
