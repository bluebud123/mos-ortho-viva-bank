#!/usr/bin/env python3
"""Build mos-viva-examiner.zip: a Claude skill (SKILL.md + the repo bundled into references/).

Run by the Pages workflow, so the download on the tracker page always matches the repo.
Usage: python scripts/build_skill_zip.py [output.zip]
"""
import pathlib, subprocess, sys, tempfile, zipfile

R = pathlib.Path(__file__).resolve().parent.parent
out = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else R / "mos-viva-examiner.zip"
with tempfile.TemporaryDirectory() as tmp:
    refs = pathlib.Path(tmp) / "references"
    subprocess.run([sys.executable, str(R / "scripts/build_gem_bundles.py"), str(refs)], check=True, stdout=subprocess.DEVNULL)
    out.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        z.write(R / "scripts/skill_template.md", "mos-viva-examiner/SKILL.md")
        for f in sorted(refs.iterdir()):
            z.write(f, f"mos-viva-examiner/references/{f.name}")
print(f"Wrote {out} ({out.stat().st_size // 1024} KB)")
