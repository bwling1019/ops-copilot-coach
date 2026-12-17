"""Offline release checks. No tenant, accounts or live participant data required."""
import re
import zipfile
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]
DIST = ROOT / "dist"
agents = DIST / "agent"
setup = (agents / "SETUP.md").read_text(encoding="utf-8")
skills = {p.parent.name: p.parent for p in (ROOT / "skills").glob("*/SKILL.md")}
archives = {p.stem: p for p in (DIST / "skills").glob("*.zip")}
assert archives.keys() == skills.keys(), "Missing or obsolete skill ZIP"
feature_map = (ROOT / "FEATURE-MAP.md").read_text(encoding="utf-8")
scope = (ROOT / "shared/business-scope.md").read_text(encoding="utf-8").strip()
for required in ("regional CoE", "IT", "unrelated", "core-system", "API/HTTP/REST",
                 "Azure AI Search", "Foundry", "coding tools", "software or libraries",
                 "Azure AI Document Intelligence", "Power Automate Premium", "Power Apps Premium",
                 "AI Builder", "Copilot Studio", "Copilot Credits", "expired"):
    assert required in scope, required
block = f"<!-- scope:start -->\n{scope}\n<!-- scope:end -->"


def check_scope(path):
    body = path.read_text(encoding="utf-8")
    assert body.count(block) == 1 and body.count("<!-- scope:start -->") == 1, path
    assert f"({path.relative_to(ROOT).as_posix()})" in feature_map, path
    return body


assigned = set()
rows = [line for line in setup.splitlines() if line.startswith("| ") and ".md |" in line]
expected_counts = {"Ask Ops": 0, "Build": 8, "Process": 2, "Insights": 1}
assert len(rows) == len(expected_counts)
assert {row.split("|")[1].strip() for row in rows} == set(expected_counts)
assert {row.split("|")[2].strip() for row in rows} == {p.name for p in agents.glob("*.md") if p.name != "SETUP.md"}
for row in rows:
    name, instructions, names, _ = (cell.strip() for cell in row.strip("|").split("|"))
    body = check_scope(agents / instructions)
    assert 0 < len(body) <= 8000, instructions
    selected = [] if names == "None" else names.split(", ")
    assert (name == "Ask Ops") == (not selected)
    assert len(selected) == expected_counts[name] <= 8
    count = 0
    for skill in selected:
        assert skill not in assigned and skill in body, skill
        assigned.add(skill)
        with zipfile.ZipFile(archives[skill]) as z:
            count += len(z.namelist())
    assert count <= 350, name
assert set(skills) - assigned == {"flow-to-guide", "excel-consolidate-reconcile"}

for name, directory in skills.items():
    assert len(check_scope(directory / "SKILL.md")) < 20000
    assert archives[name].stat().st_size <= 50_000_000
    expected = {p.relative_to(directory).as_posix(): p for p in directory.rglob("*")
                if p.is_file() and "__pycache__" not in p.parts}
    with zipfile.ZipFile(archives[name]) as z:
        assert z.testzip() is None and "SKILL.md" in z.namelist()
        assert sorted(z.namelist()) == sorted(expected), name
        for member, path in expected.items():
            assert member.count("/") <= 3 and path.stat().st_size <= 25_000_000
            assert z.read(member) == path.read_bytes(), (name, member)

for doc in [ROOT / "FEATURE-MAP.md", ROOT / "README.md", ROOT / "PROGRAM-OUTLINE.md", ROOT / "SKILL-SET-BUILD-PLAN.md",
            ROOT / "skills/AUTHORING-BRIEF.md", *agents.glob("*.md"), *(ROOT / "program").glob("*.md")]:
    for target in re.findall(r"\]\(([^)]+)\)", doc.read_text(encoding="utf-8")):
        if not target.startswith(("https://", "#")):
            assert (doc.parent / unquote(target)).exists(), (doc, target)
print(f"Verified {len(rows)} agent definitions and {len(skills)} skill packages")
