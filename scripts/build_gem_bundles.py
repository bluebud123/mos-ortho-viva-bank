#!/usr/bin/env python3
"""Bundle the repo into 10 knowledge files for the Gemini skill "mos-viva-examiner".

Gemini skills read attached files directly (no link fetching, no summaries), so
the repo is packed into ten Markdown files, each section labelled with its
source path. Re-run after big updates, then replace the files in the Drive
folder "MOS viva examiner - skill files" (same names) or re-attach them.
Usage: python scripts/build_gem_bundles.py [output_dir]   (default: gem-bundles/)
"""
import pathlib, sys

R = pathlib.Path(__file__).resolve().parent.parent
OUT = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else R / "gem-bundles"
g = lambda pat: sorted(str(p.relative_to(R)) for p in R.glob(pat) if p.is_file() and p.name != "README.md")

BUNDLES = [
    ("01-errata-topics-rules.md", "Errata (overrides everything), ranked topics, evidence register, study tips",
     ["errata.md", "pastyear/high-yield/topics-ranked.md", "evidence-register.md", "STUDY-TIPS.md"]),
    ("02-pastyear-by-examiner.md", "Past-year questions by examiner", g("pastyear/by-lecturer/*")),
    ("03-sheena-notes.md", "Sheena's high-yield notes (credit: Sheena)", g("sources/sheena/*.md")),
    ("04-gold-final-run-latest.md", "Latest gold answers (final run Oct 2026) - these win over older volumes",
     g("gold-answers/final-run-oct-2026/*")),
    ("05-long-case-cards.md", "Long-case cards, 19 families", g("gold-answers/final-run-oct-2026/long-case-cards/*.md")),
    ("06-gold-vol1-vol3.md", "Gold answers vol 1 (spine) and vol 3 (hand, paeds, sports)",
     ["gold-answers/vol1-spine-chris-chiu-kwan.md", "gold-answers/vol3-hand-paeds-sports.md"]),
    ("07-gold-vol2.md", "Gold answers vol 2 (principles, arthroplasty, oncology)",
     ["gold-answers/vol2-principles-arthroplasty-oncology.md"]),
    ("08-gold-vol4-vol5-vol6.md", "Gold answers vol 4, vol 5 mocks, vol 6 UNIMAS, foot-ankle addendum, OSCE sheet",
     ["gold-answers/vol4-trauma-spine-footankle-professional.md"] + g("gold-answers/vol5-*.md") + g("gold-answers/vol6-*.md")
     + ["gold-answers/footankle-addendum.md", "gold-answers/osce-skim-sheet.md"]),
    ("09-gold-subspecialty-hand-ukm.md", "Subspecialty bank, hand viva pack, UKM intensive",
     ["gold-answers/subspecialty-bank.md", "gold-answers/hand-viva-pack.md", "gold-answers/ukm-intensive-2026.md"]),
    ("10-mnmk-foundation.md", "MNMK comprehensive foundation (credit: MNMK) - use to teach concepts", g("sources/mnmk/*")),
]

OUT.mkdir(parents=True, exist_ok=True)
for name, title, files in BUNDLES:
    parts = [f"# {title}\n\nBundled from the MOS viva bank (github.com/bluebud123/mos-ortho-viva-bank). Each section starts with its source file path.\n"]
    for f in files:
        parts.append(f"\n\n{'=' * 53}\nSOURCE FILE: {f}\n{'=' * 53}\n\n" + (R / f).read_text(errors="ignore"))
    (OUT / name).write_text("".join(parts))
    print(f"{name}: {len(files)} files")
