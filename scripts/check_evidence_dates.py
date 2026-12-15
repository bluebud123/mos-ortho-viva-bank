#!/usr/bin/env python3
"""List rows in evidence-register.md whose review date has passed."""
import re, datetime, pathlib
today = datetime.date.today()
due = []
for line in pathlib.Path("evidence-register.md").read_text().splitlines():
    cells = [c.strip() for c in line.strip("|").split("|")]
    if len(cells) >= 4 and re.match(r"\d{4}-\d{2}", cells[3]):
        y, m = map(int, cells[3][:7].split("-"))
        if (y, m) <= (today.year, today.month):
            due.append(f"- **{cells[0]}** (`{cells[1]}`), last verified {cells[2]}, review was due {cells[3]}")
print("\n".join(due) if due else "")
