#!/usr/bin/env python3
"""Build FILES.md: every study file with its full raw link.

Some AIs (e.g. Gemini) only open links written out in full, not links
built from a pattern, so every file gets its complete URL here.
Usage: python scripts/build_index.py          (rewrite FILES.md)
       python scripts/build_index.py --check  (fail if FILES.md is out of date)
"""
import subprocess, sys, pathlib, urllib.parse

RAW = "https://raw.githubusercontent.com/bluebud123/mos-ortho-viva-bank/main/"
SKIP_PREFIX = (".github/", "scripts/")
SKIP = {"FILES.md", "LICENSE", "CLAUDE.md", "TAKEDOWN.md", "CONTRIBUTING.md"}
GROUPS = [
    ("Rules and corrections", lambda p: "/" not in p),
    ("Past-year questions", lambda p: p.startswith("pastyear/")),
    ("Latest model answers (final run, Oct 2026)", lambda p: p.startswith("gold-answers/final-run-oct-2026/") and "/long-case-cards/" not in p),
    ("Long-case cards", lambda p: "/long-case-cards/" in p),
    ("Older model answers", lambda p: p.startswith("gold-answers/")),
    ("Sheena's notes", lambda p: p.startswith("sources/sheena/")),
    ("MNMK", lambda p: p.startswith("sources/mnmk/")),
    ("Mok Ying Ren", lambda p: p.startswith("sources/mok-ying-ren/")),
    ("Progress", lambda p: p.startswith("progress/")),
    ("Other", lambda p: True),
]

def build():
    files = subprocess.run(["git", "ls-files"], capture_output=True, text=True, check=True).stdout.split("\n")
    files = sorted(f for f in files if f and not f.startswith(SKIP_PREFIX) and f not in SKIP)
    out = ["# All files, with full links", "",
           "Open any file by its exact link below. This list is rebuilt automatically; don't edit it by hand.", ""]
    done = set()
    for title, test in GROUPS:
        group = [f for f in files if f not in done and test(f)]
        if not group:
            continue
        out += [f"## {title}", ""]
        for f in group:
            out.append(f"- `{f}`: {RAW}{urllib.parse.quote(f)}")
            done.add(f)
        out.append("")
    return "\n".join(out)

if __name__ == "__main__":
    text = build()
    path = pathlib.Path("FILES.md")
    if "--check" in sys.argv:
        if not path.exists() or path.read_text() != text:
            print("::error file=FILES.md::FILES.md is out of date. Run: python scripts/build_index.py")
            sys.exit(1)
        print("FILES.md is up to date.")
    else:
        path.write_text(text)
        print(f"Wrote FILES.md")
