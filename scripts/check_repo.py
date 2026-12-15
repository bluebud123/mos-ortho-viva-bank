#!/usr/bin/env python3
"""Free safety checks for every pull request.

Fails on likely patient identifiers. Warns (does not fail) when a changed
line in gold answers or errata adds a number with no citation on that line.
Usage: python scripts/check_repo.py [files...]   (no args = whole repo)
"""
import re, subprocess, sys, pathlib

TEXT = {".md", ".txt", ".yaml", ".yml"}
PII = {
    "Malaysian IC number": re.compile(r"\b\d{6}-\d{2}-\d{4}\b"),
    "Hospital RN / MRN": re.compile(r"\b(?:RN|MRN)\s*[:#]?\s*\d{6,}\b", re.I),
    "Malaysian phone number": re.compile(r"(?<![\d/-])01\d-?\d{3,4}\s?\d{4}\b"),
    "Email address": re.compile(r"[\w.+-]+@[\w-]+\.[\w.]+"),
    "Patient name pattern": re.compile(r"\b(?:Encik|Puan|Mr|Mrs|Madam)\s+[A-Z][a-z]+\s+(?:bin|binti|a/l|a/p)\s+[A-Z]"),
}
ALLOW = re.compile(r"noreply|example\.com|@AGENTS\.md")
NUMBER = re.compile(r"\d+(?:\.\d+)?\s?(?:%|°|mm|cm|mg|g\b|kg|weeks?|months?|hours?|h\b|mmHg)")
CITE = re.compile(r"PMID|PubMed|doi|et al|\(\d{4}\)|\b(?:19|20)\d{2}\b|BOAST|NICE|CPG|AAOS|guideline|⚠️|VERIFY|\[BANK\]|\[\+HY\]", re.I)

def files(argv):
    if argv:
        return [pathlib.Path(a) for a in argv]
    return [p for p in pathlib.Path(".").rglob("*") if p.is_file() and ".git" not in p.parts]

def main():
    fails = 0
    for p in files(sys.argv[1:]):
        if p.suffix not in TEXT or not p.exists() or p.name == "check_repo.py":
            continue
        for i, line in enumerate(p.read_text(errors="ignore").splitlines(), 1):
            if ALLOW.search(line):
                continue
            for label, rx in PII.items():
                if rx.search(line):
                    print(f"::error file={p},line={i}::Possible {label}. Remove patient details.")
                    fails += 1
    # citation warning only on changed lines in a PR
    try:
        diff = subprocess.run(["git", "diff", "-U0", "origin/main...HEAD", "--", "gold-answers", "errata.md"],
                              capture_output=True, text=True).stdout
    except Exception:
        diff = ""
    cur = None
    for l in diff.splitlines():
        if l.startswith("+++ b/"):
            cur = l[6:]
        elif l.startswith("+") and not l.startswith("+++") and NUMBER.search(l) and not CITE.search(l):
            print(f"::warning file={cur}::New number without a citation on the same line: {l[1:80]}")
    if fails:
        print(f"\n{fails} possible identifier(s) found. See CONTRIBUTING.md rule 2.")
        sys.exit(1)
    print("Checks passed.")

if __name__ == "__main__":
    main()
