# Contributing

Every change is reviewed by the maintainer before it goes in. Your AI can draft changes for you; you submit them.

**You'll be credited.** When your change is merged, your GitHub name goes in the Contributors table in [`CREDITS.md`](CREDITS.md). Say in your issue or pull request if you'd rather stay anonymous.

**The easy way to suggest an edit:** open any file on GitHub and tap the ✏️ pencil. GitHub makes your own copy and sends your change to the maintainer as a pull request. Nothing goes live until the maintainer approves and merges it.

## Ways to help

| You have | Do this |
|---|---|
| A wrong fact, number or classification | Open an issue → **Report an error**. Say which file and line, what's wrong, the correct version, and the source |
| New past-year questions | Open an issue → **Add past-year questions**, or a pull request adding them to `pastyear/by-lecturer/viva-mastersheet-by-examiner.md` under the examiner's name |
| A better gold answer | Pull request editing the relevant file in `gold-answers/` |

## Rules

1. **Cite a source** for any number, threshold, trial result or classification: guideline, paper (PubMed ID if possible) or textbook page.
2. **No patient information.** No names, IC or RN numbers, dates of birth, or photos or images that could identify anyone.
3. **No copyrighted text or figures** pasted from textbooks, journals or paid sites. Summarise in your own words and cite.
4. **Keep the gold-answer format**: framing sentence → numbered points with key numbers in **bold** → "therefore" → traps.
5. **Tag certainty.** Mark anything you couldn't check as **⚠️ VERIFY**.
6. When an AI wrote the change, say so in the pull request, and check its numbers yourself.

## Automatic checks (free)

Every pull request runs `scripts/check_repo.py`:
- **Blocks** the merge if it finds a likely IC number, RN, phone number, email or patient-name pattern.
- **Warns** when a new number in `gold-answers/` or `errata.md` has no citation on the same line.

`FILES.md` (every file with its full link, for AIs that only open exact links) is rebuilt automatically whenever a file is added or renamed. Don't edit it by hand.

A monthly job opens an issue when a topic in `evidence-register.md` is due for re-verification. Anyone can pick it up.

## Session feedback (no account needed)

At the end of every session the AI asks for a 1–5 rating and fills in a FEEDBACK line: problems it found in the bank, questions missing from it, and its own mistakes. The tracker turns that into a pre-filled anonymous Google Form, so juniors only check it and tap Submit. The maintainer reviews the responses monthly and turns them into errata rows, gold-answer fixes and new past-year questions.

## When an error is confirmed

Fix the gold answer, add an `errata.md` row, **and** add the mistake as a trap question to the relevant gold-answer section ("Trap: …"). Then the next candidate gets tested on exactly what went wrong.

## Using AI to contribute

Ask your assistant:

> I think [file] is wrong about [topic]. Check it against current evidence, and if it's wrong, draft a GitHub issue using the "Report an error" template with a citation.
