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


MYR = ROOT / "sources/mok-ying-ren/README.md"


def myr_links(sections):
    """Map each topic ID to its Mok Ying Ren pages, from the table in sources/mok-ying-ren/README.md."""
    ids = [t["id"] for s in sections for t in s["topics"]]
    out = {}
    for line in MYR.read_text().splitlines():
        m = re.match(r"^\|\s*([^|]+?)\s*\|\s*(.+?)\s*\|\s*$", line)
        if not m:
            continue
        label, cell = m.groups()
        urls = re.findall(r"\((https://mokyingren\.sg/[^)]+)\)", cell)
        if not urls:
            continue
        targets = []
        r = re.match(r"^([A-J])(\d+)[–-]([A-J])?(\d+)", label)
        if r:
            targets = [f"{r.group(1)}{n}" for n in range(int(r.group(2)), int(r.group(4)) + 1)]
        elif re.match(r"^[A-J]\d+\b", label):
            targets = [label.split()[0]]
        elif re.match(r"^[A-J] ", label):
            targets = [i for i in ids if i.startswith(label[0]) and i[1:].isdigit()]
        for t in targets:
            if t in ids:
                out.setdefault(t, []).extend(u for u in urls if u not in out.get(t, []))
    return out


def study_prompt():
    text = START.read_text()
    box = re.search(r"```\n(.*?)\n```", text, re.S).group(1)
    lines = [l for l in box.splitlines()
             if not l.startswith(("TODAY I WANT", "MY PROGRESS"))]
    return "\n".join(lines).rstrip()


def main():
    out = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "docs/index.html"
    sections = parse_topics()
    data = {"sections": sections, "prompt": study_prompt(), "myr": myr_links(sections)}
    html = TEMPLATE.read_text().replace("/*__DATA__*/null", json.dumps(data, ensure_ascii=False))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html)
    n = sum(len(t["questions"]) for s in data["sections"] for t in s["topics"])
    print(f"Wrote {out}: 74 topics, {n} examiner questions, {len(data['myr'])} topics with Mok Ying Ren pages")


if __name__ == "__main__":
    main()
