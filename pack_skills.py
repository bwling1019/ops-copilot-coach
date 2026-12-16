"""Zip each skill for Copilot Chat / Agent Builder upload (SKILL.md at the zip root) and check limits."""
import sys, zipfile
from pathlib import Path
import yaml

ROOT = Path(__file__).parent
OUT = ROOT / "dist" / "skills"
OUT.mkdir(parents=True, exist_ok=True)
# Skills cannot read each other's files, so shared scripts are copied into each skill that uses them.
SHARED = {"draw_process.py": ["ops-case-intake", "pp-advisor"]}
for script, skills in SHARED.items():
    for s in skills:
        dst = ROOT / "skills" / s / "scripts" / script
        dst.parent.mkdir(exist_ok=True)
        dst.write_bytes((ROOT / "shared" / script).read_bytes())
# Carry the same rules into every standalone ZIP and the four paste-ready agent files.
scope = (ROOT / "shared/business-scope.md").read_text(encoding="utf-8").strip()
start, end = "<!-- scope:start -->", "<!-- scope:end -->"
block = f"{start}\n{scope}\n{end}\n\n"
for path in [*sorted((ROOT / "skills").glob("*/SKILL.md")),
             *sorted(p for p in (ROOT / "dist/agent").glob("*.md") if p.name != "SETUP.md")]:
    original = path.read_text(encoding="utf-8")
    prefix = ""
    body = original
    if path.name == "SKILL.md":
        header, sep, body = original.partition("\n---\n")
        if not sep or not header.startswith("---\n"):
            sys.exit(f"Invalid skill header in {path}")
        prefix = header + sep + "\n"
    body = body.lstrip()
    if start in body or end in body:
        if not body.startswith(start) or body.count(start) != 1 or body.count(end) != 1:
            sys.exit(f"Check scope markers in {path}")
        body = body.partition(end)[2].lstrip()
    updated = prefix + block + body
    if updated != original:
        path.write_text(updated, encoding="utf-8", newline="\n")
bad = []
for d in sorted(p for p in (ROOT / "skills").iterdir() if (p / "SKILL.md").exists()):
    text = (d / "SKILL.md").read_text(encoding="utf-8")
    fm = yaml.safe_load(text.split("---")[1])
    if fm["name"] != d.name or len(fm["description"]) > 1024 or len(text) >= 20000:
        bad.append(d.name)
    zpath = OUT / f"{d.name}.zip"
    with zipfile.ZipFile(zpath, "w", zipfile.ZIP_DEFLATED) as z:
        for f in sorted(d.rglob("*")):
            if f.is_file() and "__pycache__" not in f.parts:
                member = zipfile.ZipInfo(f.relative_to(d).as_posix())
                member.create_system = 3
                member.external_attr = 0o100644 << 16
                z.writestr(member, f.read_bytes(), compress_type=zipfile.ZIP_DEFLATED)
    print(f"{zpath.name:36} {len(text):6} chars  {zpath.stat().st_size:7} bytes")
if bad:
    sys.exit(f"ERROR: limits broken in {bad}")
