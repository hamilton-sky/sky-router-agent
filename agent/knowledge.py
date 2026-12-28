"""The knowledge pages: small Markdown files with a `tags:` line. Read only."""

import re
from pathlib import Path

FOLDER = Path(__file__).resolve().parent.parent / "knowledge"


def pages(folder=FOLDER):
    """{name: set of tags} for every page."""
    found = {}
    for path in sorted(folder.glob("*.md")):
        match = re.search(r"(?m)^tags:\s*(.+)$", path.read_text(encoding="utf-8"))
        found[path.stem] = {tag.strip().lower() for tag in match[1].split(",")} if match else set()
    return found


def words(text):
    return set(re.findall(r"[a-z0-9]+", text.lower()))


def relevant(text, folder=FOLDER, most=3):
    """The pages whose tags appear in the text, the best first. `most` of 0 or less gives none."""
    if most <= 0:
        return []
    said = words(text)
    scored = [(len(tags & said), name) for name, tags in pages(folder).items() if tags & said]
    return [name for _, name in sorted(scored, key=lambda item: (-item[0], item[1]))[:most]]
