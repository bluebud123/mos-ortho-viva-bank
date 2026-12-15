#!/usr/bin/env python3
"""Build the tracker page (docs/index.html) from the repo.

Reads the 74 topics and their examiner questions from
pastyear/high-yield/topics-ranked.md, and the study prompt from START-HERE.md,
and injects both into scripts/tracker_template.html. Run by the Pages workflow
on every push, so the page always matches the topic list and the prompt.
Usage: python scripts/build_tracker.py [output.html]
"""
import json, re, sys, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
TOPICS = ROOT / "pastyear/high-yield/topics-ranked.md"
START = ROOT / "START-HERE.md"
TEMPLATE = ROOT / "scripts/tracker_template.html"


def clean(text):
    text = re.sub(r"\*\*(.+?)\*\*", r"\1", text)
    text = text.replace("➕", "").replace("**", "")
    return re.sub(r"\s+", " ", text).strip(" .")


def parse_topics():
    sections, current, topic = [], None, None
    for line in TOPICS.read_text().splitlines():
        m = re.match(r"^# ([A-J]) · (.+)$", line)
        if m:
            current = {"letter": m.group(1), "name": m.group(2).title(), "topics": []}
            sections.append(current)
            topic = None
            continue
        m = re.match(r"^## ([A-J]\d+) · (.+?)(?:\s+★(\d+)\+?)?\s*$", line)
        if m and current is not None:
            topic = {"id": m.group(1), "name": m.group(2).strip(),
                     "stars": int(m.group(3)) if m.group(3) else 0,
                     "plus": "+" if "★" in line and line.rstrip().endswith("+") else "",
                     "questions": [], "examiners": ""}
            current["topics"].append(topic)
            continue
        if topic is None or not line.strip() or line.startswith("---"):
            continue
        if line.startswith("*") and not line.startswith("**") and line.rstrip().endswith("*"):
            topic["examiners"] = line.strip("* ")
            topic = None  # examiners line closes the topic
            continue
        if not topic["questions"]:
            topic["questions"] = [q for q in (clean(p) for p in line.split(" · ")) if q]
    count = sum(len(s["topics"]) for s in sections)
    if count != 74:
        sys.exit(f"Expected 74 topics, found {count}. Check topics-ranked.md.")
    empty = [t["id"] for s in sections for t in s["topics"] if not t["questions"]]
    if empty:
        sys.exit(f"Topics with no questions: {empty}")
    return sections


def study_prompt():
    text = START.read_text()
    box = re.search(r"```\n(.*?)\n```", text, re.S).group(1)
    lines = [l for l in box.splitlines()
             if not l.startswith(("TODAY I WANT", "MY PROGRESS"))]
    return "\n".join(lines).rstrip()


def main():
    out = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "docs/index.html"
    data = {"sections": parse_topics(), "prompt": study_prompt()}
    html = TEMPLATE.read_text().replace("/*__DATA__*/null", json.dumps(data, ensure_ascii=False))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html)
    n = sum(len(t["questions"]) for s in data["sections"] for t in s["topics"])
    print(f"Wrote {out}: 74 topics, {n} examiner questions")


if __name__ == "__main__":
    main()
